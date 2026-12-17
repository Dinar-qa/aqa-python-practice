BASE_URL = "https://dummyjson.com"


def test_login_and_get_current_user(api_session):
    payload = {
        "username": "emilys",
        "password": "emilyspass"
    }

    login_response = api_session.post(f"{BASE_URL}/auth/login", json=payload, timeout=10)

    assert login_response.status_code == 200

    token = login_response.json().get("accessToken")
    assert token is not None

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = api_session.get(f"{BASE_URL}/auth/me", headers=headers, timeout=10)

    assert response.status_code == 200

    body = response.json()

    assert body.get("username") == payload["username"]


def test_get_current_user_without_token(api_session):
    auth_response = api_session.get(f"{BASE_URL}/auth/me", timeout=10)

    assert auth_response.status_code == 401
