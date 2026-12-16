import pytest
from schemas.product import Product

BASE_URL = "https://dummyjson.com"


def test_get_single_product(api_session):
    response = api_session.get(f"{BASE_URL}/products/1", timeout=10)

    assert response.status_code == 200

    body = response.json()
    product = Product.model_validate(body)

    assert product.id == 1
    assert product.title == "Essence Mascara Lash Princess"
    assert product.price > 0


def test_get_nonexistent_product(api_session):
    response = api_session.get(f"{BASE_URL}/products/999999", timeout=10)

    assert response.status_code == 404

    body = response.json()
    assert "Product with id '999999' not found" in body["message"]


def test_create_product(api_session):
    payload = {
        "title": "iphone",
        "price": 100000
    }

    response = api_session.post(f"{BASE_URL}/products/add", json=payload, timeout=10)

    assert response.status_code == 201

    body = response.json()

    assert body.get("id") is not None
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


def test_update_product(api_session):
    payload = {
        "title": "samsung",
        "price": 200000
    }

    response = api_session.put(f"{BASE_URL}/products/1", json=payload, timeout=10)

    assert response.status_code == 200

    body = response.json()

    assert body.get("id") == 1
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


def test_delete_product(api_session):
    response = api_session.delete(f"{BASE_URL}/products/1", timeout=10)

    assert response.status_code == 200

    body = response.json()
    assert body.get("id") == 1
    assert body.get("isDeleted") is True
    assert body.get("deletedOn") is not None


@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_get_products_by_id(api_session, product_id):
    response = api_session.get(f"{BASE_URL}/products/{product_id}", timeout=10)

    assert response.status_code == 200

    body = response.json()
    product = Product.model_validate(body)

    assert product.id == product_id
    assert product.price > 0
