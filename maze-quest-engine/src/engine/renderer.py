"""Plain-text rendering for maze grids."""


def render_grid(grid, player=None):
    rows = []
    for y, row in enumerate(grid.cells):
        chars = list(row)
        if player is not None and player.y == y and 0 <= player.x < grid.width:
            chars[player.x] = "@"
        rows.append("".join(chars))
    return "\n".join(rows)


def render_status(player, score):
    return f"{player.name} | HP {player.health} | Score {score}"
