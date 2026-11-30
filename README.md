# Lab Equipment Inventory Checker (Assignment #06)

Read-only eligibility verification service for university hardware lab equipment loans, implemented in Python (`src/`) alongside an equivalent low-code version in Appsmith Cloud.

## Project Structure

- `src/catalog.py` — Fictional read-only sample equipment catalog (`LAPTOP-01`, `ARDUINO-02`, `PROJECTOR-03`).
- `src/validator.py` — Pure input validation (`item_id` normalization/existence and strict integer `quantity` bounds `1..10`, rejecting booleans).
- `src/inventory.py` — Core eligibility rules (`APPROVED`, `UNKNOWN_ITEM`, `INVALID_QUANTITY`, `ITEM_IN_MAINTENANCE`, `INSUFFICIENT_STOCK`) without mutating catalog state.
- `src/cli.py` — Command-line interface for running eligibility checks.
- `tests/test_inventory.py` — Automated test suite (`T1–T8` shared contract tests + `2` regression tests from agentic code review).

## Setup & Run Instructions

1. Activate your Python environment (Python 3.10+ with `pytest` installed):
   ```bash
   conda activate dl