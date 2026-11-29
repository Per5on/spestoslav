import hashlib

from fastapi.testclient import TestClient

from app import thumbnails
from app.main import app


def test_catalogue_thumbnail_remains_available_offline_with_matching_digest(monkeypatch):
    monkeypatch.setattr(thumbnails, "engine", None)
    client = TestClient(app)
    manifest = client.get("/api/v1/thumbnails/catalogue")
    assert manifest.status_code == 200
    images = manifest.json()["images"]
    for code in ("milk", "air-fryer"):
        url = images[code]
        expected_hash = url.split("?v=")[1]
        image = client.get(url)
        assert image.status_code == 200
        assert image.headers["content-type"] == "image/webp"
        assert hashlib.sha256(image.content).hexdigest() == expected_hash
        assert client.get(url.split("?")[0], params={"v": "0" * 64}).status_code == 404
