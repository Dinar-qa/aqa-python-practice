API_RESPONSE = {
    "status": "ok",
    "orders": [
        {"id": 101, "amount": 50.0, "status": "paid", "is_refunded": False},
        {"id": 102, "amount": 120.5, "status": "pending"},
        {"id": 103, "amount": 0.0, "status": "paid", "is_refunded": False},
        {"id": 104, "amount": 80.0, "status": "paid", "is_refunded": True},
    ],
}


def extract_valid_paid_orders(payload: dict) -> list:
    valid_ids = []
    orders = payload.get("orders", [])

    # Напиши цикл for по списку orders:
    # Добавь в valid_ids поле "id" заказа, если одновременно выполняются 3 условия:
    # 1) status равен "paid"
    # 2) is_refunded не равно True (подсказка: order.get("is_refunded", False) is False)
    # 3) amount больше 0 (подсказка: order.get("amount", 0) > 0)
    for order in orders:
        if order.get("status") == "paid" and order.get("is_refunded", False) is False and order.get("amount", 0) > 0:
            valid_ids.append(order.get("id"))

    return valid_ids


assert extract_valid_paid_orders(API_RESPONSE) == [101]
assert extract_valid_paid_orders({"status": "ok", "orders": []}) == []

print("Задача с разбором ответа API полностью решена!")



PRODUCTS_RESPONSE = {
    "items": [
        {"sku": "A1", "price": 100, "in_stock": True},
        {"sku": "B2", "price": 50},
        {"sku": "C3", "price": 0, "in_stock": True},
        {"sku": "D4", "price": 200, "in_stock": False},
    ]
}

def get_available_skus(data: dict) -> list:
    sku = []
    for item in data.get("items", []):
        if item.get("in_stock", False) is True and item.get("price", 0) > 0:
            sku.append(item.get("sku"))
    return sku
