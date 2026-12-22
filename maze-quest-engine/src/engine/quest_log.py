"""Track named objectives and their completion state."""
class QuestLog:
    def __init__(self):
        self._quests = {}
    def add(self, quest_id, description):
        if not quest_id or quest_id in self._quests:
            raise ValueError("quest id must be new and non-empty")
        self._quests[quest_id] = {"description": description, "complete": False}
    def complete(self, quest_id):
        if quest_id not in self._quests:
            raise KeyError(quest_id)
        self._quests[quest_id]["complete"] = True
    def pending(self):
        return tuple(key for key, value in self._quests.items() if not value["complete"])
