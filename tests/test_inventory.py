import pytest

from sandbox.inventory import Inventory, OutOfStock


def test_fixture_values(inventory):
    assert inventory.quantity("bolt") == 4
    assert inventory.total() == 14
    assert len(inventory) == 2


def test_add(inventory):
    inventory.add("washer", 6)
    assert inventory.quantity("washer") == 6
    assert "washer" in inventory


def test_add_rejects_zero(inventory):
    with pytest.raises(ValueError):
        inventory.add("bolt", 0)


def test_remove(inventory):
    inventory.remove("nut", 4)
    assert inventory.quantity("nut") == 6


def test_remove_last_item_drops_sku(inventory):
    inventory.remove("bolt", 4)
    assert "bolt" not in inventory


def test_remove_unknown_sku(inventory):
    with pytest.raises(KeyError):
        inventory.remove("gear")


def test_remove_more_than_available(inventory):
    with pytest.raises(OutOfStock):
        inventory.remove("bolt", 5)


def test_save_load_roundtrip(inventory, tmp_path):
    path = tmp_path / "stock.json"
    inventory.save(path)

    restored = Inventory.load(path)

    assert restored.quantity("bolt") == 4
    assert restored.total() == inventory.total()