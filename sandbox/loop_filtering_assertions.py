accounts = [
    {"id": 10, "role": "user"},
    {"id": 20, "role": "admin"},
    {"id": 30, "role": "moderator"},
    {"id": 40, "role": "admin"},
]

admin_ids = []

# Напиши цикл for по списку accounts:
# если role у текущего аккаунта равна "admin", добавь его "id" в список admin_ids
for account in accounts:
    if account.get("role") == "admin":
        admin_ids.append(account.get("id"))


assert admin_ids == [20, 40], f"Ожидали [20, 40], получили {admin_ids}"
print("Фильтрация через цикл прошла!")