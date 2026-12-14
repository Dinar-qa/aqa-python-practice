API_RESPONSE = {
    "status": "ok",
    "meta": {"total": 4, "currency": "USD"},
    "orders": [
        {"id": 101, "amount": 50.0, "status": "paid", "is_refunded": False},
        {"id": 102, "amount": 120.5, "status": "pending"},
        {"id": 103, "amount": 0.0, "status": "paid", "is_refunded": False},
        {"id": 104, "amount": 80.0, "status": "paid", "is_refunded": True},
    ],
}


def extract_valid_paid_orders(payload: dict) -> list[int]:
    valid_ids = []
    for order in payload.get("orders", []):
        is_paid = order.get("status") == "paid"
        not_refunded = order.get("is_refunded", False) is False
        has_positive_amount = order.get("amount", 0) > 0

        if is_paid and not_refunded and has_positive_amount:
            valid_ids.append(order["id"])

    return valid_ids
