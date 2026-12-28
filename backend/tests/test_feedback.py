"""Feedback is durably accepted while optional email delivery stays disabled."""

import smtplib

import httpx
import pytest
from sqlalchemy import select

from app import feedback
import test_locality_search as fixture
from app.main import app
from app.models import FeedbackSubmission
from fastapi.testclient import TestClient

client = TestClient(app)
BODY = {
    "name": "Preview test",
    "email": "sender@example.invalid",
    "phone": "+359 000 000 000",
    "message": "Synthetic feedback integration test.",
}


@pytest.fixture(autouse=True)
def environment(monkeypatch):
    fixture.setup_function()
    for key in (
        "FEEDBACK_DELIVERY_ENABLED",
        "FEEDBACK_PROVIDER",
        "FEEDBACK_BREVO_API_KEY",
        "FEEDBACK_SMTP_HOST",
        "FEEDBACK_SMTP_USER",
        "FEEDBACK_SMTP_PASSWORD",
        "FEEDBACK_FROM",
        "FEEDBACK_RATE_LIMIT_SECRET",
    ):
        monkeypatch.delenv(key, raising=False)
    yield
    fixture.teardown_function()


def submissions():
    with fixture.TestingSessionLocal() as db:
        return db.scalars(
            select(FeedbackSubmission).order_by(FeedbackSubmission.submitted_at)
        ).all()


def test_disabled_email_still_accepts_and_persists_feedback(monkeypatch):
    def forbidden(_payload):
        raise AssertionError("Email delivery must remain disabled")

    monkeypatch.setattr(feedback, "deliver", forbidden)
    available = client.get("/api/v1/feedback/availability")
    assert available.status_code == 200
    assert available.json() == {"available": True, "delivery_enabled": False}
    assert available.headers["cache-control"] == "no-store"

    response = client.post("/api/v1/feedback", json=BODY)
    assert response.status_code == 202
    assert response.json() == {"status": "accepted", "delivery_status": "PENDING"}
    assert response.headers["cache-control"] == "no-store"

    rows = submissions()
    assert len(rows) == 1
    row = rows[0]
    assert (row.name, row.email, row.phone, row.message) == (
        BODY["name"], BODY["email"], BODY["phone"], BODY["message"]
    )
    assert row.source == "mobile_app"
    assert row.delivery_status == "PENDING"
    assert row.delivery_attempts == 0
    assert row.next_attempt_at is None
    assert len(row.email_hash) == len(row.source_hash) == 64


def test_recipient_cannot_be_supplied_and_fields_are_validated():
    for change in (
        {"recipient": "other@example.invalid"},
        {"email": "bad-email"},
        {"name": "Test\\r\\nBcc: attacker@example.invalid"},
        {"message": "short"},
    ):
        assert client.post("/api/v1/feedback", json={**BODY, **change}).status_code == 422
    assert submissions() == []


def test_persistent_rate_limit_is_shared_and_keeps_accepted_messages():
    for _ in range(5):
        response = client.post("/api/v1/feedback", json=BODY)
        assert response.status_code == 202
    limited = client.post("/api/v1/feedback", json=BODY)
    assert limited.status_code == 429
    assert limited.headers["retry-after"] == "600"
    assert len(submissions()) == 5


def configure_smtp(monkeypatch):
    for key, value in {
        "FEEDBACK_DELIVERY_ENABLED": "true",
        "FEEDBACK_PROVIDER": "smtp",
        "FEEDBACK_SMTP_HOST": "smtp.example.invalid",
        "FEEDBACK_SMTP_USER": "test-only",
        "FEEDBACK_SMTP_PASSWORD": "test-only-not-a-real-secret",
        "FEEDBACK_FROM": "app@example.invalid",
    }.items():
        monkeypatch.setenv(key, value)


def test_smtp_adapter_uses_fixed_recipient_and_tls(monkeypatch):
    configure_smtp(monkeypatch)
    monkeypatch.setenv("FEEDBACK_RECIPIENT", "attacker@example.invalid")
    received = {}

    class SMTP:
        def __init__(self, host, port, timeout):
            received.update(host=host, port=port)

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def starttls(self, context):
            received["tls"] = bool(context.check_hostname)

        def login(self, user, password):
            received["login"] = True

        def send_message(self, letter):
            received["letter"] = letter
            return {}

    monkeypatch.setattr(smtplib, "SMTP", SMTP)
    feedback.deliver(feedback.Feedback(**BODY))
    assert received["letter"]["To"] == "ivo77@duck.com"
    assert received["letter"]["Reply-To"] == BODY["email"]
    assert received["letter"]["From"] == "app@example.invalid"
    assert received["tls"] and received["login"]


def configure_brevo(monkeypatch):
    monkeypatch.setenv("FEEDBACK_DELIVERY_ENABLED", "true")
    monkeypatch.setenv("FEEDBACK_PROVIDER", "brevo")
    monkeypatch.setenv("FEEDBACK_BREVO_API_KEY", "synthetic-test-only-key")
    monkeypatch.setenv("FEEDBACK_FROM", "verified@example.invalid")


def test_brevo_adapter_uses_https_fixed_recipient_and_no_secret_in_result(monkeypatch):
    configure_brevo(monkeypatch)
    captured = {}

    def post(url, **options):
        captured.update(url=url, **options)
        return httpx.Response(201, json={"messageId": "synthetic-provider-acceptance"})

    monkeypatch.setattr(httpx, "post", post)
    feedback.deliver(feedback.Feedback(**BODY))
    assert captured["url"] == "https://api.brevo.com/v3/smtp/email"
    assert captured["json"]["to"] == [{"email": "ivo77@duck.com"}]
    assert captured["json"]["replyTo"] == {"email": BODY["email"]}
    assert captured["json"]["sender"]["email"] == "verified@example.invalid"
    assert captured["headers"]["api-key"] == "synthetic-test-only-key"
    assert captured["timeout"] == 10


def test_brevo_rejection_is_not_treated_as_provider_acceptance(monkeypatch):
    configure_brevo(monkeypatch)
    monkeypatch.setattr(
        httpx, "post", lambda *args, **kwargs: httpx.Response(503, json={})
    )
    with pytest.raises(ValueError, match="provider unavailable"):
        feedback.deliver(feedback.Feedback(**BODY))
