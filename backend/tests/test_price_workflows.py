from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"


def load_workflow(name):
    path = WORKFLOWS / name
    return yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def test_daily_category_import_schedule_and_branch_gate():
    workflow = load_workflow("daily-category-prices.yml")

    assert workflow["on"]["schedule"] == [
        {"cron": "0 6 * * *", "timezone": "Europe/Sofia"}
    ]
    assert workflow["jobs"]["import"]["if"] == "github.ref == 'refs/heads/main'"

    steps = workflow["jobs"]["import"]["steps"]
    dry_run = next(
        i for i, step in enumerate(steps)
        if " --dry-run" in step.get("run", "")
    )
    import_step = next(
        i for i, step in enumerate(steps)
        if step.get("name") == "Import category prices"
    )
    assert dry_run < import_step


def test_daily_publication_schedule_and_branch_gate():
    workflow = load_workflow("daily-price-publication.yml")

    assert workflow["on"]["schedule"] == [
        {"cron": "0 7 * * *", "timezone": "Europe/Sofia"}
    ]
    assert workflow["jobs"]["publish"]["if"] == "github.ref == 'refs/heads/main'"


def test_publication_requires_successful_same_day_scheduled_import():
    workflow = load_workflow("daily-price-publication.yml")
    steps = workflow["jobs"]["publish"]["steps"]
    gate = steps[0]

    assert gate["name"] == "Require today's successful category import"
    script = gate["run"]
    assert "daily-category-prices.yml/runs" in script
    assert 'event=schedule' in script
    assert '.head_branch == "main"' in script
    assert '.event == "schedule"' in script
    assert '.created_at | startswith($day)' in script
    assert '.status == "completed"' in script
    assert '.conclusion == "success"' in script

    checkout = next(i for i, step in enumerate(steps) if step.get("uses", "").startswith("actions/checkout@"))
    assert steps.index(gate) < checkout
