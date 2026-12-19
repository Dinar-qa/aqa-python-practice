from config import TEST_USERNAME, TEST_PASSWORD
import pytest


@pytest.mark.smoke
def test_login_and_get_current_user(auth_client):
    payload = {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    }

    login_response = auth_client.login(payload)

    assert login_response.status_code == 200

    token = login_response.json().get("accessToken")
    assert token is not None

    response = auth_client.get_current_user(token)

    assert response.status_code == 200

    body = response.json()

    assert body.get("username") == payload["username"]


@pytest.mark.regression
def test_get_current_user_without_token(auth_client):
    auth_response = auth_client.get_current_user()

    assert auth_response.status_code == 401
