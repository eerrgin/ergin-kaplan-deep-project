import unittest
from src.mechanics.door_schedule import DoorSchedule
class DoorScheduleTests(unittest.TestCase):
    def test_only_scheduled_turns_open(self):
        door=DoorSchedule([2,5]); self.assertTrue(door.is_open(2)); self.assertFalse(door.is_open(3))
if __name__ == "__main__": unittest.main()
