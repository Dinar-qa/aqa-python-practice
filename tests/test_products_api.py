import requests

BASE_URL = "https://dummyjson.com"


def test_get_single_product():
    response = requests.get(f"{BASE_URL}/products/1", timeout=10)

    assert response.status_code == 200

    body = response.json()

    assert body["id"] == 1
    assert body["title"] == "Essence Mascara Lash Princess"
    assert body.get("price", 0) > 0


def test_get_nonexistent_product():
    response = requests.get(f"{BASE_URL}/products/999999", timeout=10)

    assert response.status_code == 404

    body = response.json()
    assert "Product with id '999999' not found" in body["message"]