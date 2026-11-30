MAX_BORROW_QUANTITY = 10


def validate_request(item_id: str, quantity: int, catalog: dict) -> tuple[bool, str, str]:
    """Validates item_id existence and integer quantity bounds (1..10)."""
    if not isinstance(item_id, str) or item_id == "":
        return False, "UNKNOWN_ITEM", "Item ID must be a non-empty string."

    if item_id not in catalog:
        return False, "UNKNOWN_ITEM", f"Item '{item_id}' does not exist in the lab catalog."

    if not isinstance(quantity, int):
        return False, "INVALID_QUANTITY", "Quantity must be an integer."

    if quantity < 1 or quantity > MAX_BORROW_QUANTITY:
        return (
            False,
            "INVALID_QUANTITY",
            f"Quantity must be between 1 and {MAX_BORROW_QUANTITY}.",
        )

    return True, "VALID", "Input parameters are valid."