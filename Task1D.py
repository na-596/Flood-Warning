from floodsystem.stationdata import build_station_list
from floodsystem.geo import rivers_with_station


stations = build_station_list()

river = rivers_with_station(stations)

print(len(river), "stations.", "First 10 -", river [:10])
