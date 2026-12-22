import unittest
from src.engine.events import EventLog
class EventLogTests(unittest.TestCase):
    def test_latest_events_keep_order(self):
        log=EventLog(); log.record("enter"); log.record("solve")
        self.assertEqual(log.latest(1),["solve"])
    def test_empty_event_rejected(self):
        with self.assertRaises(ValueError): EventLog().record(" ")
if __name__ == "__main__": unittest.main()
