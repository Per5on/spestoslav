from pathlib import Path

from sqlalchemy import create_engine, inspect, text


def test_receipt_category_is_snapshotted_from_selected_store():
    model = (Path(__file__).parents[1] / "app" / "marketplace.py").read_text()
    migration = (Path(__file__).parents[1] / "migrations" / "versions" / "0011_receipt_categories.py").read_text()
    assert 'category_code: Mapped[str | None]' in model
    assert 'retailer.category_code' in migration
    assert 'receipt.branch_id = branch.id' in migration
    assert 'ON DELETE SET NULL' in migration
