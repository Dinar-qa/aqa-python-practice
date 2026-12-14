response = {
    "user_id": 42,
    "role": "admin",
    "is_active": True,
    "balance": 150,
}

# 1. Проверяем, что role равна "admin"
assert response.get("role") == "admin"

# 2. Допиши проверку, что is_active равно True
assert response.get("is_active") is True

# 3. Допиши проверку, что balance больше 100
assert response.get("balance") > 100

# 4. Допиши проверку, что если ключа "bonus" нет в словаре, .get("bonus", 0) вернет 0
assert response.get("bonus", 0) == 0

print("Все проверки прошли!")