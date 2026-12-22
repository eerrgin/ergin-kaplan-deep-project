"""Small inventory abstraction with item counts."""

from collections import Counter


class Inventory:
    def __init__(self):
        self._items = Counter()

    def add(self, item, quantity=1):
        if not item or quantity < 1:
            raise ValueError("item and positive quantity are required")
        self._items[item] += quantity

    def remove(self, item, quantity=1):
        if quantity < 1 or self._items[item] < quantity:
            return False
        self._items[item] -= quantity
        if self._items[item] == 0:
            del self._items[item]
        return True

    def count(self, item):
        return self._items[item]

    def has(self, item, quantity=1):
        return self.count(item) >= quantity

    def items(self):
        return dict(self._items)
