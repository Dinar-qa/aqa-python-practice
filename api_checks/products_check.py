import requests

BASE_URL = "https://dummyjson.com/products/1"

response = requests.get(BASE_URL, timeout=10)

assert response.status_code == 200

body = response.json()

assert body["id"] == 1
assert body["title"] == "Essence Mascara Lash Princess"
assert body.get("price", 0) > 0
