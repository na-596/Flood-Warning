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


def risk_level(stations):
    severe_list = ()
    high_list = ()
    moderate_list = ()
    low_list = ()
    level_list = ()
    for station in stations:
        f(x) = 
        for x in range(15):
            level_list.append(f(x))
            level_list = sorted(level_list)
            f_max = level_list[14]
            if f_max < 1:
                low_list.append([station.town])
            elif f_max > 1 and f_max < 2:
                moderate_list.append([station.town])
            elif f_max > 2 and f_max < 3:
                high_list.append([station.town])
            else:
                severe_list.append([station.town])
    return low_list, moderate_list, high_list, severe_list


def list_dictionaries(lst):
    dictionary = {}
    for item in lst:
        if item in dictionary:
            dictionary[item] += 1
        else:
            dictionary[item] = 1
    return dictionary

def overall_flood_risk(town):
    #dict1 = list_dictionaries(low_list)
    #dict2 = list_dictionaries(moderate_list)
    #dict3 = list_dictionaries(high_list)
    #dict4 = list_dictionaries(severe_list)  
    sum = dict4[town]*4 + dict3[town]*3 + dict2[town]*2 + dict1[town]*1
    weighted_average = sum/(dict4[town] + dict3[town] + dict2[town] + dict1[town])
    if weighted_average > 3.5:
        return "Severe"
    if weighted_average < 3.5 and weighted_average > 2.5:
        return "High"
    if weighted_average < 2.5 and weighted_average > 1.5:
        return "Moderate"
    else:
        return "Low" 


def n_riskiest_towns(N):
    for station in stai


