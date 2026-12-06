"""The EKATTE cross-reference: matching rules, identity parity with the importer, and safe, repeatable loading."""

import json
import os
import sys
import uuid
import zipfile
from datetime import date
from pathlib import Path

import pytest
from app.db import Base, normalize_database_url
from app.main import app  # noqa: F401 — register runtime models
from app.models import Locality, LocalityEkatte
from sqlalchemy import create_engine, select

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import import_localities_to_db as importer  # noqa: E402
import load_locality_ekatte as loader  # noqa: E402


def row(name, municipality, oblast, admin="", latin=None, municipality_name=None):
    return {
        "settlement_name_bg": name, "settlement_name_latin": latin or name, "municipality_code": municipality,
        "oblast_code": oblast, "settlement_admin_code": admin,
        "municipality_name_source": (municipality_name or municipality) + " / x", "oblast_name_source": oblast + " / x",
    }


def official(code, name, municipality, oblast, kmetstvo=""):
    return {"ekatte": code, "name": name, "obshtina": municipality, "oblast": oblast, "kmetstvo": kmetstvo,
            "obshtina_name": municipality}


def test_identity_matches_the_importer_so_links_find_their_database_rows():
    sample = row("Бургас", "BGS04", "BGS", latin="Burgas")
    assert loader.source_id(sample) == importer.identity_id(sample)


def test_matching_rules():
    rows = [
        row("София", "SOF46", "SOF"),
        row("Горна махала", "AAA01", "AAA", admin="AAA01-02"),   # two villages with one name: kmetstvo decides
        row("Лакатник", "BBB02", "BBB"),                        # two candidates, no tie-break: ambiguous
        row("Сърница", "CCC03", "CCC"),                         # municipality changed: review
        row("Банево", "DDD04", "DDD"),                          # a quarter, no official settlement
    ]
    settlements = [
        official("68134", "София", "SOF46", "SOF"),
        official("00001", "Горна махала", "AAA01", "AAA", kmetstvo="AAA01-01"),
        official("00002", "Горна махала", "AAA01", "AAA", kmetstvo="AAA01-02"),
        official("00003", "Лакатник", "BBB02", "BBB"),
        official("00004", "Лакатник", "BBB02", "BBB"),
        official("70648", "Сърница", "CCC99", "CCC"),
        official("00005", "Свободно", "EEE05", "EEE"),
    ]
    result = loader.match_localities(rows, settlements)
    assert {r["settlement_name_bg"]: i["ekatte"] for r, i in result["exact"]} == {"София": "68134", "Горна махала": "00002"}
    assert [r["settlement_name_bg"] for r, _ in result["ambiguous"]] == ["Лакатник"]
    assert [(r["settlement_name_bg"], i["ekatte"]) for r, i in result["review"]] == [("Сърница", "70648")]
    assert [r["settlement_name_bg"] for r in result["unresolved"]] == ["Банево"]
    assert {i["ekatte"] for i in result["unused"]} == {"00001", "00003", "00004", "00005"}


def test_a_code_wanted_by_two_places_is_never_assigned_to_either():
    rows = [row("Извор", "AAA01", "AAA"), row("Извор", "AAA01", "AAA", latin="Izvor 2")]
    result = loader.match_localities(rows, [official("11111", "Извор", "AAA01", "AAA")])
    assert result["exact"] == [] and len(result["ambiguous"]) == 2


def make_archive(tmp_path, count=5001):
    records = [{"Данните са актуални към": "23/12/2025", "Дата и час на изготвяне на справката": "01/01/2026 03:00"}]
    records += [official(f"{n:05d}", f"Село {n}", "AAA01", "AAA") for n in range(count)]
    path = tmp_path / "Ekatte-2025-json.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("ek_atte.json", json.dumps(records, ensure_ascii=False))
    return path


def test_archive_reading_skips_the_metadata_record_and_reads_the_date(tmp_path):
    settlements, as_of = loader.read_archive(make_archive(tmp_path))
    assert len(settlements) == 5001 and all("ekatte" in item for item in settlements)
    assert as_of == date(2025, 12, 23)


def test_a_wrong_archive_is_refused_before_anything_is_written(tmp_path):
    small = make_archive(tmp_path, count=10)
    with pytest.raises(SystemExit):
        loader.main(["--archive", str(small)])


requires_database = pytest.mark.skipif(
    not os.getenv("TEST_DATABASE_URL"), reason="Disposable PostgreSQL required"
)


@requires_database
def test_store_is_repeatable_and_never_changes_an_existing_link():
    url = os.environ["TEST_DATABASE_URL"]
    engine = create_engine(normalize_database_url(url))
    Base.metadata.create_all(engine)
    ids = {}
    with engine.begin() as db:
        for number in range(3):
            locality_id = uuid.uuid4()
            ids[f"loader-test-{number}"] = locality_id
            db.execute(Locality.__table__.insert().values(
                id=locality_id, source="GEONAMES", source_id=f"loader-test-{number}", name=f"T{number}",
                name_bg=f"Т{number}", name_latin=f"T{number}", type="OTHER", municipality="М", region="Р", on_map=True))
    try:
        as_of = date(2025, 12, 23)
        with loader.psycopg.connect(url) as conn:
            first = loader.store(conn, [("loader-test-0", "90001"), ("loader-test-1", "90002"), ("missing", "90003")], as_of)
            again = loader.store(conn, [("loader-test-0", "90001"), ("loader-test-1", "90002")], as_of)
            clash = loader.store(conn, [("loader-test-0", "90009"), ("loader-test-2", "90002")], as_of)
        assert (first["inserted"], first["not_in_database"]) == (2, 1)
        assert (again["inserted"], again["already_present"]) == (0, 2)
        assert clash["inserted"] == 0 and len(clash["conflicts"]) == 2
        with engine.connect() as db:
            codes = dict(db.execute(select(LocalityEkatte.locality_id, LocalityEkatte.ekatte_code)).all())
        assert codes[ids["loader-test-0"]] == "90001" and codes[ids["loader-test-1"]] == "90002"
        assert ids["loader-test-2"] not in codes
    finally:
        with engine.begin() as db:
            db.execute(LocalityEkatte.__table__.delete().where(LocalityEkatte.locality_id.in_(list(ids.values()))))
            db.execute(Locality.__table__.delete().where(Locality.id.in_(list(ids.values()))))