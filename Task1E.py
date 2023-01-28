from floodsystem.stationdata import build_station_list
from floodsystem.geo import rivers_by_station_number


stations = build_station_list()
moststationrivers = rivers_by_station_number(stations, 9)

print(moststationrivers [:])