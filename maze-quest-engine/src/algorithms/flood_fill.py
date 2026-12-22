"""Collect connected cells matching a target value."""
def collect(grid, start, target):
    if not grid.contains(*start) or grid.at(*start) != target:
        return set()
    pending, found = [start], set()
    while pending:
        point = pending.pop()
        if point in found:
            continue
        found.add(point)
        x, y = point
        for nxt in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if grid.contains(*nxt) and grid.at(*nxt) == target and nxt not in found:
                pending.append(nxt)
    return found
