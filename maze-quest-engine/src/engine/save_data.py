"""Convert basic game state into plain serializable data."""
def snapshot(player, score, room_id, inventory):
    return {
        "player": {"name": player.name, "x": player.x, "y": player.y, "health": player.health},
        "score": score.score,
        "room_id": room_id,
        "inventory": inventory.items(),
    }
