"""Score tracking for exploration and puzzle completion."""


class ScoreBoard:
    def __init__(self, initial=0):
        if initial < 0:
            raise ValueError("score cannot be negative")
        self._score = initial

    @property
    def score(self):
        return self._score

    def award(self, points):
        if points < 0:
            raise ValueError("awarded points cannot be negative")
        self._score += points
        return self._score

    def penalize(self, points):
        if points < 0:
            raise ValueError("penalty cannot be negative")
        self._score = max(0, self._score - points)
        return self._score
