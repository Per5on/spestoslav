from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

from app.main import working_hours
from app.models import (BranchHoursException, BranchHoursSchedule, BranchWeeklyHours, RetailerHoursSchedule, RetailerWeeklyHours, RetailerHoursException)


def test_working_hours_api_returns_verified_and_unpublished_branches():
    first_id, second_id, locality_id = uuid4(), uuid4(), uuid4()
    now = datetime.now(timezone.utc)
    first = SimpleNamespace(id=first_id, branch_name=None, address="ул. Краков 2Б")
    second = SimpleNamespace(id=second_id, branch_name=None, address="ул. Магистрална 4")
    third = SimpleNamespace(id=uuid4(), branch_name=None, address="ул. България 10")
    retailer_a = SimpleNamespace(code="kaufland", name="Kaufland", category_code="groceries")
    retailer_b = SimpleNamespace(code="technopolis", name="Technopolis", category_code="technology")
    locality = SimpleNamespace(id=locality_id, name_bg="Велико Търново", name="Veliko Tarnovo", name_latin=None, municipality="Велико Търново", region="Велико Търново")
    schedule = SimpleNamespace(
        retailer_code="kaufland", status="VERIFIED", checked_at=now,
        source_url="https://official.example/branch",
    )
    weekly = SimpleNamespace(
        retailer_code="kaufland", weekday=0, is_closed=False,
        opens_at=time(7, 0), closes_at=time(21, 30),
    )
    exception = SimpleNamespace(
        retailer_code="kaufland", exception_date=date(2026, 12, 24),
        label="Christmas Eve", is_closed=True, opens_at=None, closes_at=None,
        source_url="https://official.example/holiday",
    )

    class Rows:
        def __init__(self, rows):
            self.rows = rows
        def all(self):
            return self.rows

    class Database:
        def __init__(self):
            self.calls = 0
        def get(self, model, key):
            return locality
        def execute(self, statement):
            return Rows([
                (first, retailer_a, locality),
                (second, retailer_b, locality),
                (third, retailer_a, locality),
            ])
        def scalars(self, statement):
            self.calls += 1
            return Rows({
                1: [schedule],
                2: [weekly],
                3: [exception],
            }[self.calls])

    result = working_hours(locality_id, Database())
    assert len(result["branches"]) == 3
    verified, unpublished, same_chain = result["branches"]
    assert verified["status"] == "VERIFIED"
    assert verified["weekly"] == [{
        "weekday": 0, "is_closed": False,
        "opens_at": "07:00", "closes_at": "21:30",
    }]
    assert verified["exceptions"][0]["date"] == "2026-12-24"
    assert verified["source_url"] == "https://official.example/branch"
    assert unpublished["status"] == "NOT_PUBLISHED"
    assert unpublished["weekly"] == []
    assert unpublished["source_url"] is None
    assert same_chain["status"] == "VERIFIED"
    assert same_chain["weekly"] == verified["weekly"]
    assert same_chain["source_url"] == verified["source_url"]



def test_working_hours_mark_schedule_stale_after_monthly_review_window(monkeypatch):
    import app.main as main

    fixed_now = datetime(2026, 12, 30, 12, tzinfo=timezone.utc)

    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now.astimezone(tz) if tz else fixed_now.replace(tzinfo=None)

    monkeypatch.setattr(main, "datetime", FixedDateTime)
    branch_id, locality_id = uuid4(), uuid4()
    branch = SimpleNamespace(id=branch_id, branch_name=None, address="бул. Христо Смирненски 201")
    retailer = SimpleNamespace(code="benita", name="BENITA", category_code="fuel")
    locality = SimpleNamespace(id=locality_id, name_bg="Варна", name="Varna", name_latin=None, municipality="Варна", region="Варна")
    schedule = SimpleNamespace(
        retailer_code="benita", status="VERIFIED",
        checked_at=fixed_now - timedelta(days=30),
        source_url="https://benita.bg/бензиностанции",
    )

    class Rows:
        def __init__(self, rows):
            self.rows = rows
        def all(self):
            return self.rows

    class Database:
        def __init__(self):
            self.calls = 0
        def get(self, model, key):
            return locality
        def execute(self, statement):
            return Rows([(branch, retailer, locality)])
        def scalars(self, statement):
            self.calls += 1
            return Rows({1: [schedule], 2: [], 3: []}[self.calls])

    result = main.working_hours(locality_id, Database())
    assert result["branches"][0]["status"] == "STALE"

def test_working_hours_schema_is_additive_and_branch_scoped():
    root = Path(__file__).parents[1]
    migration = (root / "migrations/versions/0012_branch_working_hours.py").read_text()
    assert 'down_revision = "0011_receipt_categories"' in migration
    assert "REFERENCES store_branches(id) ON DELETE CASCADE" in migration
    assert "branch_weekly_hours" in migration
    assert "branch_hours_exceptions" in migration
    assert "DROP TABLE store_branches" not in migration
    assert BranchHoursSchedule.__tablename__ == "branch_hours_schedules"
    assert BranchWeeklyHours.__tablename__ == "branch_weekly_hours"
    assert BranchHoursException.__tablename__ == "branch_hours_exceptions"
    assert RetailerHoursSchedule.__tablename__ == "retailer_hours_schedules"
    assert RetailerWeeklyHours.__tablename__ == "retailer_weekly_hours"
    assert RetailerHoursException.__tablename__ == "retailer_hours_exceptions"
    retailer_migration = (root / "migrations/versions/0017_retailer_working_hours.py").read_text()
    assert 'down_revision = "0016_alternative_fuel_stations"' in retailer_migration
    assert "REFERENCES catalog_retailers(code) ON DELETE CASCADE" in retailer_migration
    assert "retailer_weekly_hours" in retailer_migration


def test_manual_official_hours_batch_has_complete_week_and_official_sources():
    import importlib.util
    script = Path(__file__).parents[2] / "scripts/import_working_hours.py"
    spec = importlib.util.spec_from_file_location("working_hours_import", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    batch = Path(__file__).parents[2] / "data/working-hours/manual-verified-2026-12-20.json"
    payload, checked_at, effective_from = module.load_batch(batch)
    assert checked_at.tzinfo is not None
    assert effective_from == date(2026, 12, 20)
    assert len(payload["records"]) == 7
    assert all(record["scope"] == "CHAIN_WIDE" for record in payload["records"])
    assert all(record["retailer_code"] for record in payload["records"])
    assert all(len(record["weekly"]) == 7 for record in payload["records"][:4])
    assert all(len(record["weekly"]) == 7 for record in payload["records"][5:7])
    assert payload["records"][4]["status"] == "NOT_PUBLISHED"
    assert len(payload["records"][4]["exceptions"]) == 4
    assert len(payload["records"][1]["exceptions"]) == 4
    assert len(payload["records"][5]["exceptions"]) == 5
    assert len(payload["records"][6]["weekly"]) == 7
    assert all(record["source_url"].startswith("https://") for record in payload["records"])
