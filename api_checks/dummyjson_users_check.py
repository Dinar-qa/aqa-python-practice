import requests

BASE_URL = "https://dummyjson.com"


def check_single_user() -> None:
    response = requests.get(f"{BASE_URL}/users/1", timeout=10)

    # 1. Проверяем HTTP-статус ответа
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    # 2. Превращаем ответ сервера из текста в привычный словарь Python
    body = response.json()

    # 3. Проверяем содержимое JSON
    assert body.get("id") == 1, f"Unexpected user id: {body.get('id')}"
    assert body.get("firstName") == "Emily", f"Unexpected name: {body.get('firstName')}"
    assert "@" in body.get("email", ""), "Email field is missing or invalid"

    print(f"GET /users/1 passed. User: {body.get('firstName')} {body.get('lastName')}")


if __name__ == "__main__":
    check_single_user()