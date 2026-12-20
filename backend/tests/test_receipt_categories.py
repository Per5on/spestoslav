from pathlib import Path
from types import SimpleNamespace

from app.receipts import infer_receipt_category


def test_receipt_category_is_inferred_from_selected_retailer():
    retailers = {
        "food-shop": SimpleNamespace(category_code="groceries"),
        "fuel-shop": SimpleNamespace(category_code="fuel"),
        "tech-shop": SimpleNamespace(category_code="technology"),
    }

    class Database:
        def get(self, model, key):
            return retailers.get(key)

    db = Database()
    for code, expected in (
        ("food-shop", "groceries"),
        ("fuel-shop", "fuel"),
        ("tech-shop", "technology"),
    ):
        assert infer_receipt_category(db, SimpleNamespace(retailer_code=code)) == expected
    assert infer_receipt_category(db, None) is None
    assert infer_receipt_category(db, SimpleNamespace(retailer_code="retired")) is None


def test_receipt_category_is_snapshotted_and_backfilled():
    model = (Path(__file__).parents[1] / "app" / "marketplace.py").read_text()
    migration = (Path(__file__).parents[1] / "migrations" / "versions" / "0011_receipt_categories.py").read_text()
    assert "category_code: Mapped[str | None]" in model
    assert "retailer.category_code" in migration
    assert "receipt.branch_id = branch.id" in migration
    assert "ON DELETE SET NULL" in migration
