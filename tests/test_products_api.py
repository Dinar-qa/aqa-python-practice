import requests
import pytest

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


def test_create_product():
    payload = {
        "title": "iphone",
        "price": 100000
    }

    response = requests.post(f"{BASE_URL}/products/add", json=payload, timeout=10)

    assert response.status_code == 201

    body = response.json()

    assert body.get("id") is not None
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


def test_update_product():
    payload = {
        "title": "samsung",
        "price": 200000
    }

    response = requests.put(f"{BASE_URL}/products/1", json=payload, timeout=10)

    assert response.status_code == 200

    body = response.json()

    assert body.get("id") == 1
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


def test_delete_product():
    response = requests.delete(f"{BASE_URL}/products/1", timeout=10)

    assert response.status_code == 200

    body = response.json()
    assert body.get("id") == 1
    assert body.get("isDeleted") is True
    assert body.get("deletedOn") is not None


@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_get_products_by_id(product_id):
    response = requests.get(f"{BASE_URL}/products/{product_id}", timeout=10)

    assert response.status_code == 200

    body = response.json()
    assert body.get("id") == product_id
    assert body.get("price", 0) > 0
