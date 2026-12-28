"""Durable feedback inbox; provider delivery is a separate, disabled-by-default concern."""

import hashlib
import hmac
import os
import re
import smtplib
import ssl
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage

import httpx
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import func, or_, select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .db import get_db
from .models import FeedbackSubmission

router = APIRouter(prefix="/api/v1/feedback")
RECIPIENT = "ivo77@duck.com"


class Feedback(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=254)
    phone: str | None = Field(default=None, max_length=40)
    message: str = Field(min_length=10, max_length=5000)

    @field_validator("name", "email", "phone")
    @classmethod
    def no_header_controls(cls, value):
        if value and any(ord(c) < 32 or ord(c) == 127 for c in value):
            raise ValueError("Invalid contact details")
        return value

    @field_validator("email")
    @classmethod
    def email_shape(cls, value):
        if not re.fullmatch(r"[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+", value):
            raise ValueError("Invalid email")
        return value


def provider():
    return os.getenv("FEEDBACK_PROVIDER", "brevo").strip().lower()


def configured():
    if os.getenv("FEEDBACK_DELIVERY_ENABLED", "false").lower() != "true":
        return False
    if provider() == "brevo":
        required = ("FEEDBACK_BREVO_API_KEY", "FEEDBACK_FROM")
    elif provider() == "smtp":
        required = (
            "FEEDBACK_SMTP_HOST",
            "FEEDBACK_SMTP_USER",
            "FEEDBACK_SMTP_PASSWORD",
            "FEEDBACK_FROM",
        )
    else:
        return False
    return all(os.getenv(key) for key in required)


def content(payload: Feedback):
    return f"Име: {payload.name}\nТелефон: {payload.phone or '—'}\nЕл. поща: {payload.email}\n\n{payload.message}"


def _identifier_hash(value: str) -> str:
    # The DB connection string is already a server-only secret and avoids adding
    # another production setting solely to pseudonymize short-lived rate keys.
    secret = (
        os.getenv("FEEDBACK_RATE_LIMIT_SECRET")
        or os.getenv("DATABASE_URL")
        or "local-feedback-rate-limit"
    ).encode()
    return hmac.new(secret, value.encode(), hashlib.sha256).hexdigest()


def _lock_rate_limit_identities(db: Session, identifiers: tuple[str, ...]) -> None:
    """Serialize matching email/source limits across API instances on PostgreSQL."""
    if db.get_bind().dialect.name != "postgresql":
        return
    for identifier in sorted(set(identifiers)):
        lock_id = int(identifier[:16], 16)
        if lock_id >= 2**63:
            lock_id -= 2**64
        db.execute(text("SELECT pg_advisory_xact_lock(:lock_id)"), {"lock_id": lock_id})


def deliver(payload: Feedback):
    """Provider adapter for a future persistent worker; never called by POST /feedback."""
    if provider() == "brevo":
        response = httpx.post(
            "https://api.brevo.com/v3/smtp/email",
            headers={"api-key": os.environ["FEEDBACK_BREVO_API_KEY"]},
            json={
                "sender": {"name": "Спестовник", "email": os.environ["FEEDBACK_FROM"]},
                "to": [{"email": RECIPIENT}],
                "replyTo": {"email": payload.email},
                "subject": "Спестовник — Обратна връзка",
                "textContent": content(payload),
            },
            timeout=10,
        )
        if response.status_code != 201:
            raise ValueError("Email provider unavailable")
        acknowledgement = response.json()
        receipt = (
            acknowledgement.get("messageId")
            if isinstance(acknowledgement, dict)
            else None
        )
        if not isinstance(receipt, str) or not receipt.strip():
            raise ValueError("Email provider did not acknowledge acceptance")
        return
    deliver_smtp(payload)


def deliver_smtp(payload: Feedback):
    letter = EmailMessage()
    letter["Subject"] = "Спестовник — Обратна връзка"
    letter["From"] = os.environ["FEEDBACK_FROM"]
    letter["To"] = RECIPIENT
    letter["Reply-To"] = payload.email
    letter.set_content(content(payload))
    port = int(os.getenv("FEEDBACK_SMTP_PORT", "587"))
    context = ssl.create_default_context()
    transport = smtplib.SMTP_SSL if port == 465 else smtplib.SMTP
    options = {"context": context} if port == 465 else {}
    with transport(
        os.environ["FEEDBACK_SMTP_HOST"], port, timeout=10, **options
    ) as smtp:
        if port != 465:
            smtp.starttls(context=context)
        smtp.login(
            os.environ["FEEDBACK_SMTP_USER"], os.environ["FEEDBACK_SMTP_PASSWORD"]
        )
        if smtp.send_message(letter):
            raise smtplib.SMTPException("Recipient refused")


@router.get("/availability")
def availability(response: Response, db: Session = Depends(get_db)):
    response.headers["Cache-Control"] = "no-store"
    try:
        db.execute(select(FeedbackSubmission.id).limit(1))
    except SQLAlchemyError:
        db.rollback()
        return {"available": False, "delivery_enabled": configured()}
    return {"available": True, "delivery_enabled": configured()}


@router.post("", status_code=202)
def send(payload: Feedback, request: Request, response: Response, db: Session = Depends(get_db)):
    response.headers["Cache-Control"] = "no-store"
    now = datetime.now(timezone.utc)
    email_hash = _identifier_hash(payload.email.strip().lower())
    source_address = request.client.host if request.client else "unknown"
    source_hash = _identifier_hash(source_address)
    _lock_rate_limit_identities(db, (email_hash, source_hash))
    recent = db.scalar(
        select(func.count())
        .select_from(FeedbackSubmission)
        .where(
            FeedbackSubmission.submitted_at >= now - timedelta(minutes=10),
            or_(
                FeedbackSubmission.email_hash == email_hash,
                FeedbackSubmission.source_hash == source_hash,
            ),
        )
    ) or 0
    if recent >= 5:
        raise HTTPException(429, "Please try later", headers={"Retry-After": "600"})

    db.add(
        FeedbackSubmission(
            name=payload.name,
            email=payload.email.strip().lower(),
            phone=payload.phone,
            message=payload.message,
            source="mobile_app",
            email_hash=email_hash,
            source_hash=source_hash,
            delivery_status="PENDING",
            delivery_attempts=0,
        )
    )
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(503, "Feedback could not be saved") from None

    # A 202 means the database durably accepted the message. It does not mean
    # an email was sent; the persistent PENDING record is retained for later.
    return {"status": "accepted", "delivery_status": "PENDING"}
