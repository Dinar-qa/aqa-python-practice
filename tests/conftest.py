import pytest
import requests


@pytest.fixture(scope="session")
def api_session():
    with requests.Session() as session:
        yield session
