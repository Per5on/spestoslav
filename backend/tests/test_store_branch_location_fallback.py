from sqlalchemy.dialects import postgresql

from app.main import StoreBranchResponse, _branch_matches_locality
from app.models import Locality


def test_branch_location_fallback_matches_settlement_and_municipality():
    locality = Locality(
        id="00000000-0000-0000-0000-000000000001",
        name="Balchik",
        name_bg="Балчик",
        name_latin="Balchik",
        municipality="Балчик",
        region="Добрич",
        type="OTHER",
        source="test",
        source_id="test-balchik",
        on_map=True,
    )

    sql = str(_branch_matches_locality(locality).compile(dialect=postgresql.dialect()))

    assert "store_branches.locality_id" in sql
    assert "store_branches.settlement" in sql
    assert "store_branches.city" in sql
    assert "store_branches.municipality" in sql


def test_store_response_allows_text_located_branch_and_source_link():
    branch = StoreBranchResponse(
        id="branch-1",
        retailer_code="benita",
        retailer_name="BENITA",
        category_code="fuel",
        locality_id=None,
        locality_name="Златни пясъци",
        branch_name="BENITA 25",
        address="к.к. Златни пясъци, до хотел Берлин",
        source_url="https://benita.bg/бензиностанции",
    )

    assert branch.locality_id is None
    assert branch.locality_name == "Златни пясъци"
    assert branch.source_url.endswith("/бензиностанции")
