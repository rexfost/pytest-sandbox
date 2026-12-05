from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


class OutOfStock(Exception):
    pass


class Inventory:
    def __init__(self, items: dict[str, int] | None = None) -> None:
        self._items = Counter(items or {})

    def add(self, sku: str, qty: int = 1) -> None:
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._items[sku] += qty

    def remove(self, sku: str, qty: int = 1) -> None:
        if qty <= 0:
            raise ValueError("qty must be positive")
        if sku not in self._items:
            raise KeyError(sku)
        if self._items[sku] < qty:
            raise OutOfStock(f"{sku}: have {self._items[sku]}, want {qty}")
        self._items[sku] -= qty
        if self._items[sku] == 0:
            del self._items[sku]

    def quantity(self, sku: str) -> int:
        return self._items.get(sku, 0)

    def total(self) -> int:
        return sum(self._items.values())

    def items(self):
        return dict(self._items).items()

    def save(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps(dict(self._items)), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "Inventory":
        return cls(json.loads(Path(path).read_text(encoding="utf-8")))

    def __len__(self) -> int:
        return len(self._items)

    def __contains__(self, sku: object) -> bool:
        return sku in self._items

    def __repr__(self) -> str:
        return f"Inventory({dict(self._items)!r})"