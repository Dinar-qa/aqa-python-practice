import pytest
import allure

from config import TEST_USERNAME, TEST_PASSWORD


@allure.feature("Auth")
@allure.title("Login")
@pytest.mark.smoke
def test_login_and_get_current_user(auth_client):
    payload = {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    }
    with allure.step("Take token"):
        login_response = auth_client.login(payload)

        assert login_response.status_code == 200

        token = login_response.json().get("accessToken")
        assert token is not None

    with allure.step("Request /auth/me with token"):
        response = auth_client.get_current_user(token)

        assert response.status_code == 200

    with allure.step("Check username"):
        body = response.json()
        assert body.get("username") == payload["username"]


@allure.feature("Auth")
@allure.title("Get current user without token")
@pytest.mark.regression
def test_get_current_user_without_token(auth_client):
    auth_response = auth_client.get_current_user()

    assert auth_response.status_code == 401
