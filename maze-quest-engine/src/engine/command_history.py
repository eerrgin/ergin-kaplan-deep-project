"""Bounded history of player command strings."""
class CommandHistory:
    def __init__(self, limit=50):
        if limit < 1:
            raise ValueError("history limit must be positive")
        self.limit = limit
        self._commands = []
    def add(self, command):
        if not command or not command.strip():
            return
        self._commands.append(command.strip())
        self._commands = self._commands[-self.limit:]
    def recent(self, count=10):
        if count < 0:
            raise ValueError("count cannot be negative")
        return self._commands[-count:] if count else []
