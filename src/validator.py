MAX_BORROW_QUANTITY = 10


def validate_request(item_id: str, quantity: int, catalog: dict) -> tuple[bool, str, str]:
    """Validates normalized item_id existence and strict integer quantity bounds (1..10)."""
    if not isinstance(item_id, str):
        return False, "UNKNOWN_ITEM", "Item ID must be a non-empty string."

    normalized_id = item_id.strip()
    if not normalized_id:
        return False, "UNKNOWN_ITEM", "Item ID must be a non-empty string."

    if normalized_id not in catalog:
        return False, "UNKNOWN_ITEM", f"Item '{normalized_id}' does not exist in the lab catalog."

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        return False, "INVALID_QUANTITY", "Quantity must be a strict integer (booleans rejected)."

    if quantity < 1 or quantity > MAX_BORROW_QUANTITY:
        return (
            False,
            "INVALID_QUANTITY",
            f"Quantity must be between 1 and {MAX_BORROW_QUANTITY}.",
        )

    return True, "VALID", "Input parameters are valid."