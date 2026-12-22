"""Reusable lock requiring a named key."""
class Lock:
    def __init__(self, key_name):
        if not key_name:
            raise ValueError("key name is required")
        self.key_name = key_name
        self.opened = False
    def try_open(self, key_ring):
        if self.opened:
            return True
        if key_ring.use(self.key_name):
            self.opened = True
        return self.opened
