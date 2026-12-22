"""Count completed player turns."""
class TurnCounter:
    def __init__(self):
        self.value = 0
    def advance(self, amount=1):
        if amount < 1:
            raise ValueError("turn increment must be positive")
        self.value += amount
        return self.value
    def reset(self):
        self.value = 0
