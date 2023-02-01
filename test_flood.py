from floodsystem.stationdata import update_water_levels
from floodsystem.station import MonitoringStation
from floodsystem.utils import sorted_by_key
from floodsystem.flood import stations_level_over_threshold
from floodsystem.flood import stations_highest_rel_level

    # Create stations
s_id = "test-s-id"
m_id = "test-m-id"
label = "a"
coord = (-2.0, 4.0)
trange = (1, 2)
river = "River A"
town = "Town A"
a = MonitoringStation(s_id, m_id, label, coord, trange, river, town)
s_id = "test-s-id"
m_id = "test-m-id"
label = "b"
coord = (-2.0, 4.0)
trange = (1, 2)
river = "River B"
town = "Town B"
b = MonitoringStation(s_id, m_id, label, coord, trange, river, town)
s_id = "test-s-id"
m_id = "test-m-id"
label = "c"
coord = (-2.0, 4.0)
trange = (1, 2)
river = "River C"
town = "Town C"
c = MonitoringStation(s_id, m_id, label, coord, trange, river, town)
    #create d with inconsisten trange
s_id = "test-s-id"
m_id = "test-m-id"
label = "d"
coord = (-2.0, 4.0)
trange = (2, 1)
river = "River D"
town = "Town D"
d = MonitoringStation(s_id, m_id, label, coord, trange, river, town)

stations = [a,b,c,d]


a.latest_level = 1
b.latest_level = 1.5
c.latest_level = 2
d.latest_level = 2.5

def test_stations_level_over_threshold():   

    #asserting stations_level_over_threshold function for list
    assert stations_level_over_threshold(stations, 1.6) == []
    assert stations_level_over_threshold(stations, 0.9) == [("c", 1)]
    assert stations_level_over_threshold(stations, 0.4) == [("c", 1), ("b", 0.5)]

def test_stations_highest_rel_level():

    assert stations_highest_rel_level(stations,1) == [("c", 1)]
    assert stations_highest_rel_level(stations,2) == [("c", 1), ("b", 0.5)]
    assert stations_highest_rel_level(stations,3) == [("c", 1), ("b", 0.5), ("a", 0)]
    assert stations_highest_rel_level(stations,4) == [("c", 1), ("b", 0.5), ("a", 0)]


