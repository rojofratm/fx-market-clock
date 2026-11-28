import unittest
from datetime import datetime, timezone
from market_clock import status
class TestClock(unittest.TestCase):
    def test_weekend(self):
        self.assertFalse(any(x['active'] for x in status(datetime(2026,1,4,12,tzinfo=timezone.utc)).values()))
