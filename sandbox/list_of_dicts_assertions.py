users = [
    {"id": 1, "name": "Alex", "is_active": True},
    {"id": 2, "name": "Maria", "is_active": False},
]

# 1. Проверяем имя первого пользователя (индекс 0)
assert users[0].get("name") == "Alex"

# 2. Допиши проверку, что id второго пользователя (индекс 1) равен 2
assert users[1].get("id") == 2

# 3. Допиши проверку, что второй пользователь НЕ активен (is_active is False)
assert users[1].get("is_active") is False

# 4. Допиши проверку, что всего в списке users ровно 2 элемента (используй функцию len(users))
assert len(users) == 2

print("Проверки списка словарей прошли!")