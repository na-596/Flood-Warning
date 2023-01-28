import unittest
from floodsystem.geo import rivers_with_station
from floodsystem.stationdata import build_station_list

stations = build_station_list()

class TestRiversWithStation(unittest.TestCase):
    def test_return_type(self):
        result = rivers_with_station(stations)
        self.assertIsInstance(result, list)
        self.assertTrue(len(result) != 0)

    def test_unique_rivers(self):
        result = rivers_with_station(stations)
        self.assertEqual(len(set(result)), len(result))

    def test_alphabetical_order(self):
        result = rivers_with_station(stations)
        self.assertEqual(result, sorted(result))

if __name__ == '__main__':
    unittest.main()
