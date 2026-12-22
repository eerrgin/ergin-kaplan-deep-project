"""Symbolic color-code validation without terminal color dependencies."""
class ColorCode:
    def __init__(self, solution):
        self.solution = tuple(solution)
    def check(self, attempt):
        return tuple(str(value).casefold() for value in attempt) == tuple(
            str(value).casefold() for value in self.solution
        )
