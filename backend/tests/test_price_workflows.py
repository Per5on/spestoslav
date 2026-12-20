from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"


def load_workflow(name):
    path = WORKFLOWS / name
    return yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def test_automated_price_collection_and_publication_are_disabled():
    disabled_jobs = {
        "daily-category-prices.yml": "import",
        "daily-price-publication.yml": "publish",
        "refresh-price-publication.yml": "publish",
        "daily-price-checks.yml": "check",
    }
    for filename, job_name in disabled_jobs.items():
        workflow = load_workflow(filename)
        assert "schedule" not in workflow["on"]
        assert "workflow_dispatch" in workflow["on"]
        assert workflow["jobs"][job_name]["if"] == "false"


def test_receipt_worker_remains_scheduled_but_fuelo_collection_is_disabled():
    workflow = load_workflow("backend-workers.yml")
    assert workflow["on"]["schedule"] == [{"cron": "*/15 * * * *"}]
    assert workflow["jobs"]["receipt-ocr"]["if"] != "false"
    assert workflow["jobs"]["fuelo"]["if"] == "false"


def test_manual_price_import_covers_all_three_categories():
    import sys

    sys.path.insert(0, str(ROOT))
    from scripts import import_manual_prices

    assert import_manual_prices.CATEGORIES == {"groceries", "technology", "fuel"}
    assert import_manual_prices.MAX_VALIDITY["groceries"].days == 31
    assert import_manual_prices.MAX_VALIDITY["technology"].days == 31
    assert import_manual_prices.MAX_VALIDITY["fuel"].total_seconds() == 24 * 60 * 60


def test_manual_price_batch_is_the_only_enabled_price_entry_path():
    instructions = (ROOT / "docs" / "MANUAL_PRICE_ENTRY.md").read_text(encoding="utf-8")
    importer = (ROOT / "scripts" / "import_manual_prices.py").read_text(encoding="utf-8")
    assert "transcribe" in instructions.lower()
    assert "without --apply" in importer
    assert 'parser.add_argument("--apply"' in importer
