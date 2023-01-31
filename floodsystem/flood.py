from floodsystem.stationdata import update_water_levels
from floodsystem.station import MonitoringStation
from .utils import sorted_by_key

def stations_level_over_threshold(stations, tol):
    stations_level_over = []
    for station in stations:
     if station.typical_range_consistent() == True:
          rw_level = station.relative_water_level()
          #checking none types don't mess up the mathematical function
          if rw_level is not None and rw_level > tol:
             stations_level_over.append((station.name, rw_level))
    stations_level_over = sorted_by_key(stations_level_over,1)

            
    return stations_level_over[::-1]




def stations_highest_rel_level(stations, N):
    stations_by_relative_level = []
    for station in stations:
        if station.relative_water_level() is not None:
            stations_by_relative_level.append((station.name, station.relative_water_level()))
    stations_by_relative_level = sorted(stations_by_relative_level, key=lambda x: x[1], reverse=True)
    stations_by_relative_level = stations_by_relative_level[:N]
    return stations_by_relative_level