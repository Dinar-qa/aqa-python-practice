import pytest
import requests

from clients.auth_client import AuthClient
from clients.products_client import ProductsClient

BASE_URL = "https://dummyjson.com"


@pytest.fixture(scope="function")
def api_session():
    with requests.Session() as session:
        yield session


@pytest.fixture(scope="function")
def products_client(api_session):
    return ProductsClient(api_session, BASE_URL)

@pytest.fixture(scope="function")
def auth_client(api_session):
    return AuthClient(api_session, BASE_URL)