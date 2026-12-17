import pytest
import requests


@pytest.fixture(scope="function")
def api_session():
    with requests.Session() as session:
        yield session
