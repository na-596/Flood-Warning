from floodsystem.station import MonitoringStation
from floodsystem.stationdata import build_station_list
stations = build_station_list()
for station in stations:
    if station.name == "Sheffield Carr Brook Screen":
        print(station.typical_range)