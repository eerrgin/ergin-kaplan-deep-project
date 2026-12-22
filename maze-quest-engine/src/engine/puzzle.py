"""Answer checking for small text puzzles."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Puzzle:
    prompt: str
    answer: str
    hint: str = ""

    def check(self, guess):
        return str(guess).strip().casefold() == self.answer.strip().casefold()
