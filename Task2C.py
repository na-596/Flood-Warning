from floodsystem.stationdata import build_station_list
from floodsystem.flood import stations_highest_rel_level
from floodsystem.station import MonitoringStation
from floodsystem.stationdata import update_water_levels
from floodsystem.station import MonitoringStation
from floodsystem.utils import sorted_by_key
stations = build_station_list()
update_water_levels(stations)
print(stations_highest_rel_level(stations,10))
