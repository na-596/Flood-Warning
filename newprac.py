from floodsystem.station import MonitoringStation
from floodsystem.stationdata import build_station_list
stations = build_station_list()
for station in stations:
    if station.name == "Surfleet Sluice":
        print(station.typical_range[1])
