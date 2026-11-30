from copy import deepcopy

SAMPLE_CATALOG = {
    "LAPTOP-01": {
        "name": "Dell XPS 15 Lab Unit",
        "stock": 3,
        "maintenance": False,
    },
    "ARDUINO-02": {
        "name": "Arduino Uno R4 Kit",
        "stock": 5,
        "maintenance": True,
    },
    "PROJECTOR-03": {
        "name": "Epson Portable Projector",
        "stock": 0,
        "maintenance": False,
    },
}


def get_catalog_snapshot() -> dict:
    """Returns a deep copy of the fictional lab catalog to prevent accidental mutation."""
    return deepcopy(SAMPLE_CATALOG)