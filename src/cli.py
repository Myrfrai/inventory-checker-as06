import sys
from src.inventory import check_loan_eligibility


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python -m src.cli <ITEM_ID> <QUANTITY> [maintenance:true|false]")
        sys.exit(1)

    item_id = sys.argv[1]
    try:
        quantity = int(sys.argv[2])
    except ValueError:
        quantity = sys.argv[2]  # Pass raw invalid input to validator

    maint_override = None
    if len(sys.argv) >= 4:
        maint_override = sys.argv[3].strip().lower() == "true"

    result = check_loan_eligibility(item_id, quantity, is_maintenance=maint_override)
    status = "APPROVED" if result["approved"] else "REJECTED"
    print(f"[{status}] ({result['reason_code']}) {result['message']} | Remaining: {result['remaining_stock']}")


if __name__ == "__main__":
    main()