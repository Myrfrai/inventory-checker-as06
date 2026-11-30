from copy import deepcopy
from src.catalog import SAMPLE_CATALOG
from src.inventory import check_loan_eligibility


def test_t1_normal_approval():
    res = check_loan_eligibility("LAPTOP-01", 2, is_maintenance=False)
    assert res["approved"] is True
    assert res["reason_code"] == "APPROVED"
    assert res["remaining_stock"] == 1


def test_t2_exact_stock_boundary():
    res = check_loan_eligibility("LAPTOP-01", 3, is_maintenance=False)
    assert res["approved"] is True
    assert res["reason_code"] == "APPROVED"
    assert res["remaining_stock"] == 0


def test_t3_insufficient_stock():
    res = check_loan_eligibility("LAPTOP-01", 4, is_maintenance=False)
    assert res["approved"] is False
    assert res["reason_code"] == "INSUFFICIENT_STOCK"
    assert res["remaining_stock"] == 3


def test_t4_item_in_maintenance():
    res = check_loan_eligibility("ARDUINO-02", 1, is_maintenance=True)
    assert res["approved"] is False
    assert res["reason_code"] == "ITEM_IN_MAINTENANCE"


def test_t5_zero_quantity_rejected():
    res = check_loan_eligibility("LAPTOP-01", 0, is_maintenance=False)
    assert res["approved"] is False
    assert res["reason_code"] == "INVALID_QUANTITY"


def test_t6_exceeds_max_borrow_cap():
    res = check_loan_eligibility("LAPTOP-01", 11, is_maintenance=False)
    assert res["approved"] is False
    assert res["reason_code"] == "INVALID_QUANTITY"


def test_t7_unknown_item_rejected():
    res = check_loan_eligibility("UNKNOWN-99", 1, is_maintenance=False)
    assert res["approved"] is False
    assert res["reason_code"] == "UNKNOWN_ITEM"


def test_t8_catalog_immutability_across_repeated_checks():
    before = deepcopy(SAMPLE_CATALOG)
    check_loan_eligibility("LAPTOP-01", 2, is_maintenance=False)
    check_loan_eligibility("LAPTOP-01", 4, is_maintenance=False)
    check_loan_eligibility("ARDUINO-02", 1, is_maintenance=True)
    assert SAMPLE_CATALOG == before

def test_fix1_boolean_quantity_rejected():
    res = check_loan_eligibility("LAPTOP-01", True, is_maintenance=False)
    assert res["approved"] is False
    assert res["reason_code"] == "INVALID_QUANTITY"


def test_fix2_whitespace_item_id_normalized():
    res = check_loan_eligibility("  LAPTOP-01  ", 1, is_maintenance=False)
    assert res["approved"] is True
    assert res["reason_code"] == "APPROVED"
    assert res["remaining_stock"] == 2