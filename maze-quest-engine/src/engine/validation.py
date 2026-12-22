"""Reusable validation for maze coordinates and identifiers."""

def require_identifier(value, field="identifier"):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be non-empty text")
    return value.strip()


def require_coordinate(position):
    if (not isinstance(position, tuple) or len(position) != 2
            or any(not isinstance(part, int) for part in position)):
        raise ValueError("position must be a pair of integers")
    return position
