"""Simple dialogue tree with explicit response choices."""
class DialogueNode:
    def __init__(self, text, choices=None):
        if not text:
            raise ValueError("dialogue text is required")
        self.text = text
        self.choices = dict(choices or {})
    def choose(self, label):
        if label not in self.choices:
            raise KeyError(label)
        return self.choices[label]
