"""A compact B-Tree map used for primary-key indexing.

This is an in-memory index, not a disk-page implementation. Keys must be
mutually orderable. Duplicate keys replace their associated values.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


@dataclass
class _Node(Generic[K, V]):
    leaf: bool = True
    keys: list[K] = field(default_factory=list)
    values: list[V] = field(default_factory=list)
    children: list["_Node[K, V]"] = field(default_factory=list)


class BTree(Generic[K, V]):
    """B-Tree mapping with minimum degree >= 2."""

    def __init__(self, minimum_degree: int = 2) -> None:
        if isinstance(minimum_degree, bool) or not isinstance(minimum_degree, int) or minimum_degree < 2:
            raise ValueError("minimum_degree must be an integer >= 2")
        self.minimum_degree = minimum_degree
        self._root: _Node[K, V] = _Node()
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def get(self, key: K, default: V | None = None) -> V | None:
        node = self._root
        while True:
            index = self._lower_bound(node.keys, key)
            if index < len(node.keys) and node.keys[index] == key:
                return node.values[index]
            if node.leaf:
                return default
            node = node.children[index]

    def __contains__(self, key: object) -> bool:
        try:
            marker = object()
            return self.get(key, marker) is not marker  # type: ignore[arg-type]
        except TypeError:
            return False

    @staticmethod
    def _lower_bound(keys: list[K], key: K) -> int:
        low, high = 0, len(keys)
        while low < high:
            middle = (low + high) // 2
            if keys[middle] < key:
                low = middle + 1
            else:
                high = middle
        return low

    def insert(self, key: K, value: V) -> None:
        if key in self:
            self._replace(self._root, key, value)
            return
        root = self._root
        max_keys = 2 * self.minimum_degree - 1
        if len(root.keys) == max_keys:
            new_root = _Node[K, V](leaf=False, children=[root])
            self._split_child(new_root, 0)
            self._root = new_root
        self._insert_non_full(self._root, key, value)
        self._size += 1

    def _replace(self, node: _Node[K, V], key: K, value: V) -> None:
        index = self._lower_bound(node.keys, key)
        if index < len(node.keys) and node.keys[index] == key:
            node.values[index] = value
        elif not node.leaf:
            self._replace(node.children[index], key, value)

    def _split_child(self, parent: _Node[K, V], index: int) -> None:
        degree = self.minimum_degree
        full = parent.children[index]
        right = _Node[K, V](leaf=full.leaf)
        median_key, median_value = full.keys[degree - 1], full.values[degree - 1]
        right.keys = full.keys[degree:]
        right.values = full.values[degree:]
        full.keys = full.keys[:degree - 1]
        full.values = full.values[:degree - 1]
        if not full.leaf:
            right.children = full.children[degree:]
            full.children = full.children[:degree]
        parent.keys.insert(index, median_key)
        parent.values.insert(index, median_value)
        parent.children.insert(index + 1, right)

    def _insert_non_full(self, node: _Node[K, V], key: K, value: V) -> None:
        index = self._lower_bound(node.keys, key)
        if node.leaf:
            node.keys.insert(index, key)
            node.values.insert(index, value)
            return
        if len(node.children[index].keys) == 2 * self.minimum_degree - 1:
            self._split_child(node, index)
            if key > node.keys[index]:
                index += 1
        self._insert_non_full(node.children[index], key, value)

    def items(self) -> list[tuple[K, V]]:
        result: list[tuple[K, V]] = []

        def walk(node: _Node[K, V]) -> None:
            for index, key in enumerate(node.keys):
                if not node.leaf:
                    walk(node.children[index])
                result.append((key, node.values[index]))
            if not node.leaf:
                walk(node.children[-1])

        walk(self._root)
        return result
