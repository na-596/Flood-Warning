from floodsystem.stationdata import update_water_levels
from floodsystem.station import MonitoringStation
from .utils import sorted_by_key
def stations_level_over_threshold(stations, tol):
    update_water_levels(stations)
    stations_level_over = []
    for station in stations:
        if station.typical_range_consistent(station) == True and station.relative_water_level >  tol:
                stations_level_over.append((station, MonitoringStation.relative_water_level))
    

    return stations_level_over


def stations_highest_rel_level(stations, N):
    stations_by_relative_level = []
    for station in stations:
        stations_by_relative_level.append((station.name, station.relative_water_level))
    stations_by_relative_level = sorted_by_key(stations_by_relative_level,1)
    return stations_by_relative_level
