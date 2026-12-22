"""Track one-time gameplay achievements."""
class AchievementBook:
    def __init__(self, achievements=()):
        self._known = set(achievements)
        self._earned = set()
    def unlock(self, achievement):
        if achievement not in self._known:
            raise KeyError(achievement)
        self._earned.add(achievement)
        return achievement not in self._earned
    def earned(self, achievement):
        return achievement in self._earned
    def all_earned(self):
        return frozenset(self._earned)
