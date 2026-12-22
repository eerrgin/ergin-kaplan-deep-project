"""Render a map with unrevealed cells hidden."""
def conceal(rows, revealed, marker="?"):
    output = []
    for y, row in enumerate(rows):
        output.append("".join(cell if (x, y) in revealed else marker
                              for x, cell in enumerate(row)))
    return tuple(output)
