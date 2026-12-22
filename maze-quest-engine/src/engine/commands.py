"""Parse simple player commands without executing game actions."""

def parse_command(line):
    parts = line.strip().lower().split()
    if not parts:
        return None, ()
    return parts[0], tuple(parts[1:])
