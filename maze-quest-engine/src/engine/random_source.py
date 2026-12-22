"""Centralized deterministic random source."""
import random

class RandomSource:
    def __init__(self, seed=None):
        self._random = random.Random(seed)
    def choose(self, values):
        if not values:
            raise ValueError("cannot choose from an empty sequence")
        return self._random.choice(values)
    def integer(self, lower, upper):
        if lower > upper:
            raise ValueError("lower bound exceeds upper bound")
        return self._random.randint(lower, upper)
