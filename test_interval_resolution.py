import unittest

from interval_resolution import resolve_provider_interval


class IntervalResolutionTest(unittest.TestCase):
    def test_five_minute_aliases(self):
        self.assertEqual(resolve_provider_interval("5m"), "5min")
        self.assertEqual(resolve_provider_interval("5min"), "5min")

    def test_fifteen_minute_aliases(self):
        self.assertEqual(resolve_provider_interval("15m"), "15min")
        self.assertEqual(resolve_provider_interval("15min"), "15min")
        self.assertNotEqual(resolve_provider_interval("15min"), "1h")

    def test_one_hour_aliases(self):
        self.assertEqual(resolve_provider_interval("1h"), "1h")
        self.assertEqual(resolve_provider_interval("60min"), "1h")

    def test_unknown_interval_is_rejected(self):
        self.assertIsNone(resolve_provider_interval("15minutes"))
        self.assertIsNone(resolve_provider_interval("2m"))
        self.assertIsNone(resolve_provider_interval(""))


if __name__ == "__main__":
    unittest.main()
