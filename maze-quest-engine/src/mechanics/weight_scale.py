"""Compare object weight with a required scale value."""
class WeightScale:
    def __init__(self, target):
        self.target = target
    def balanced(self, weights):
        return sum(weights) == self.target
