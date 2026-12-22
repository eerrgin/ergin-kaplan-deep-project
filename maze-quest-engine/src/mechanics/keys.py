"""Named keys collected by the player."""
class KeyRing:
    def __init__(self):
        self._keys = set()
    def collect(self, key):
        if not key:
            raise ValueError("key name is required")
        self._keys.add(key)
    def use(self, key):
        if key not in self._keys:
            return False
        self._keys.remove(key)
        return True
    def contains(self, key):
        return key in self._keys
