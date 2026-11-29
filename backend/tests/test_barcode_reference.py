from unittest.mock import patch

from fastapi.testclient import TestClient
import httpx

from app.main import app


def test_product_reference_requires_exact_gtin_and_keeps_external_identity_separate():
    client = TestClient(app)
    path = "/api/v1/products/barcode-reference/3017620422003"
    request = httpx.Request("GET", "https://world.openfoodfacts.org")
    product = {"code": "3017620422003", "product_name": "Nutella", "brands": "Ferrero", "quantity": "400 g"}
    with patch("app.main.httpx.get") as upstream:
        upstream.return_value = httpx.Response(200, request=request, json={"status": 1, "product": product})
        result = client.get(path)
        assert result.json() == {"name": "Nutella", "brand": "Ferrero", "quantity": "400 g"}
        assert upstream.call_args.args[0].endswith("/3017620422003")
        upstream.return_value = httpx.Response(200, request=request, json={
            "status": 1, "product": {**product, "code": "4006381333931"},
        })
        assert client.get(path).status_code == 404
        upstream.side_effect = httpx.ReadTimeout("timeout")
        assert client.get(path).status_code == 503
        assert client.get(path[:-1] + "4").status_code == 422
        assert upstream.call_count == 3
