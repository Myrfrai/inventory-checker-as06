from src.catalog import get_catalog_snapshot
from src.validator import validate_request


def check_loan_eligibility(
    item_id: str,
    quantity: int,
    is_maintenance: bool | None = None,
    catalog: dict | None = None,
) -> dict:
    """
    Evaluates whether `quantity` units of `item_id` can be borrowed.
    Never mutates the provided or default catalog.
    """
    active_catalog = catalog if catalog is not None else get_catalog_snapshot()

    is_valid, code, msg = validate_request(item_id, quantity, active_catalog)
    if not is_valid:
        return {
            "approved": False,
            "reason_code": code,
            "message": msg,
            "remaining_stock": 0,
        }

    normalized_id = item_id.strip()
    item = active_catalog[normalized_id]
    maintenance_flag = item["maintenance"] if is_maintenance is None else bool(is_maintenance)

    if maintenance_flag:
        return {
            "approved": False,
            "reason_code": "ITEM_IN_MAINTENANCE",
            "message": f"{item['name']} ({normalized_id}) is currently under maintenance.",
            "remaining_stock": item["stock"],
        }

    if quantity > item["stock"]:
        return {
            "approved": False,
            "reason_code": "INSUFFICIENT_STOCK",
            "message": (
                f"Insufficient stock for {item['name']}: requested {quantity}, "
                f"available {item['stock']}."
            ),
            "remaining_stock": item["stock"],
        }

    remaining = item["stock"] - quantity
    return {
        "approved": True,
        "reason_code": "APPROVED",
        "message": f"Approved: {quantity} x {item['name']} available ({remaining} left).",
        "remaining_stock": remaining,
    }