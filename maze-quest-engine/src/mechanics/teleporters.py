"""Paired teleport destinations."""
class TeleporterNetwork:
    def __init__(self):
        self._links = {}
    def connect(self, first, second):
        if first == second:
            raise ValueError("teleporter endpoints must differ")
        self._links[first] = second
        self._links[second] = first
    def destination(self, point):
        return self._links.get(point)
