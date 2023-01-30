from haversine import haversine
from floodsystem.geo import stations_by_distance
from floodsystem.utils import sorted_by_key  # noqa
from floodsystem.geo import stations_within_radius
def test_haversine():
    assert round(haversine((35.6894875, 139.6917064), (-33.8599358, 151.2111111)), 3)
    #test known inputs
    #same point should have zero
    assert round(haversine((27,12), (27,12)),2) == 0.0
    assert round(haversine((52.2296756, 21.0122287), (51.509865, -0.118092)), 2) == 1447.81
    assert round(haversine((35.6894875, 139.6917064), (-33.8599358, 151.2111111)), 2) == 7825.68

 

#tested distance using google
from floodsystem.stationdata import build_station_list
stations = build_station_list()
def teststations_within_radius():
    assert stations_within_radius(stations, [52.2053, 0.1218], 10) == ['Bin Brook', 'Cambridge Baits Bite', "Cambridge Byron's Pool",
 'Cambridge Jesus Lock', 'Comberton', 'Dernford', 'Girton',
 'Haslingfield Burnt Mill', 'Lode', 'Oakington', 'Stapleford']

import unittest
from floodsystem.geo import rivers_with_station
from floodsystem.stationdata import build_station_list
from floodsystem.geo import stations_by_river
from floodsystem.geo import rivers_with_station
from floodsystem.geo import rivers_by_station_number

#Task 1D Part 1
def test_not_empty():
    result = rivers_with_station(stations)
    assert len(result) > 0

def test_unique_rivers():
    result = rivers_with_station(stations)
    assert len(set(result)) == len(result)

def test_alphabetical_order():
    result = rivers_with_station(stations)
    assert result == sorted(result)

#Task 1D Part 2


def test_unique_rivers():
    result = stations_by_river(stations)
    assert len(set(result)) == len(result)

def test_alphabetical_order():
    result = stations_by_river(stations)
    assert result == sorted(result)
    
#Task 1E
def test_not_less_than_n_items():
    result = rivers_by_station_number(stations, 9)
    assert len(result) >= 9

