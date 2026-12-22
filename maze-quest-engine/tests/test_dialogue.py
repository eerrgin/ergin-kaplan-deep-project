import unittest
from src.engine.dialogue import DialogueNode
class DialogueTests(unittest.TestCase):
    def test_choice_returns_next_node(self):
        node=DialogueNode("Choose",{"help":"hint"})
        self.assertEqual(node.choose("help"),"hint")
    def test_unknown_choice_fails(self):
        with self.assertRaises(KeyError): DialogueNode("Choose").choose("leave")
if __name__ == "__main__": unittest.main()
