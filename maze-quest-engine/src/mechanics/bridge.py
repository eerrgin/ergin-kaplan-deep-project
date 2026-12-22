"""Bridge durability and safe crossing checks."""
class Bridge:
    def __init__(self, durability):
        if durability < 0:
            raise ValueError("durability cannot be negative")
        self.durability = durability
    @property
    def safe(self):
        return self.durability > 0
    def cross(self, wear=1):
        if wear < 0:
            raise ValueError("wear cannot be negative")
        if not self.safe:
            return False
        self.durability = max(0, self.durability - wear)
        return True
