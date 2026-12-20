import allure
import pytest

from schemas.product import Product, ProductsResponse


@allure.feature("Products")
@allure.title("Get product id=1")
@pytest.mark.smoke
def test_get_single_product(products_client):
    response = products_client.get_product(1)

    assert response.status_code == 200

    body = response.json()
    product = Product.model_validate(body)

    assert product.id == 1
    assert product.title == "Essence Mascara Lash Princess"
    assert product.price > 0


@allure.feature("Products")
@allure.title("Get nonexistent product")
@pytest.mark.regression
def test_get_nonexistent_product(products_client):
    response = products_client.get_product(999999)

    assert response.status_code == 404

    body = response.json()
    assert "Product with id '999999' not found" in body["message"]


@allure.feature("Products")
@allure.title("Create product")
@pytest.mark.regression
def test_create_product(products_client, fake):
    payload = {
        "title": fake.word(),
        "price": fake.random_int(min=10, max=100)
    }

    response = products_client.create_product(payload)

    assert response.status_code == 201

    body = response.json()

    assert body.get("id") is not None
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


@allure.feature("Products")
@allure.title("Update product")
@pytest.mark.regression
def test_update_product(products_client, fake):
    payload = {
        "title": fake.word(),
        "price": fake.random_int(min=10, max=100)
    }

    response = products_client.update_product(1, payload)

    assert response.status_code == 200

    body = response.json()

    assert body.get("id") == 1
    assert body.get("title") == payload["title"]
    assert body.get("price") == payload["price"]


@allure.feature("Products")
@allure.title("Delete product")
@pytest.mark.regression
def test_delete_product(products_client):
    response = products_client.delete_product(1)

    assert response.status_code == 200

    body = response.json()
    assert body.get("id") == 1
    assert body.get("isDeleted") is True
    assert body.get("deletedOn") is not None


@allure.feature("Products")
@allure.title("Get product by id: {product_id}")
@pytest.mark.regression
@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_get_products_by_id(products_client, product_id):
    response = products_client.get_product(product_id)

    assert response.status_code == 200

    body = response.json()
    product = Product.model_validate(body)

    assert product.id == product_id
    assert product.price > 0


@allure.feature("Products")
@allure.title("Get products with pagination")
@pytest.mark.regression
def test_products_pagination(products_client):
    params = {
        "limit": 5,
        "skip": 10
    }

    response = products_client.get_products(params)

    assert response.status_code == 200

    body = response.json()
    data = ProductsResponse.model_validate(body)

    assert len(data.products) == 5
    assert data.limit == 5
    assert data.skip == 10
    assert data.total > 0
    assert data.products[0].id > 10

