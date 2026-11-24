import pytest

from sandbox.inventory import Inventory


@pytest.fixture
def inventory() -> Inventory:
    return Inventory({"bolt": 4, "nut": 10})


@pytest.fixture
def prices() -> dict[str, float]:
    return {"bolt": 0.25, "nut": 0.1}