import unittest
from floodsystem.geo import rivers_with_station
from floodsystem.stationdata import build_station_list

stations = build_station_list()

class TestRiversWithStation(unittest.TestCase):
    def test_not_empty():
        result = rivers_with_station(stations)
        assert len(result) > 0

    def test_unique_rivers():
        result = rivers_with_station(stations)
        assert len(set(result)) == len(result)

    def test_alphabetical_order():
        result = rivers_with_station(stations)
        assert result == sorted(result)






