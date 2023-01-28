
from floodsystem.geo import stations_by_distance 
from floodsystem.stationdata import build_station_list
stations = build_station_list()
stations = stations_by_distance(stations, [52.2053, 0.1218])
print(stations[:10])
print(stations[-10:])