"""Remember and validate a sequence of observed symbols."""
class SequenceMemory:
    def __init__(self):
        self._symbols = []
    def observe(self, symbol):
        self._symbols.append(symbol)
    def matches(self, expected):
        return self._symbols == list(expected)
    def clear(self):
        self._symbols.clear()
