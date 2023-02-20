
from floodsystem.station import MonitoringStation
from .utils import sorted_by_key
from floodsystem.stationdata import build_station_list
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from floodsystem.datafetcher import fetch_measure_levels
import datetime
from floodsystem.stationdata import build_station_list
import dateutil.parser
import requests
from floodsystem.datafetcher import fetch_measure_levels
import matplotlib.pyplot as plt
import matplotlib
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


def risk_level(station_name):
    severe_list = ()
    high_list = ()
    moderate_list = ()
    low_list = ()
    level_list = ()
    stations = build_station_list()
    station_cam = None
    for station in stations:
        if station.name == station_name:
                station_cam = station
                dt = 2
                dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))
                x = matplotlib.dates.date2num(dates)
                y = levels
                p_coeff = np.polyfit(x, y, 4)
                poly = np.poly1d(p_coeff)
                for station in stations:      
                    x1 = np.linspace(x[-1]+dt, x[-1]+10, 40)
                    level_list.append(poly(x1))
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

def weighted_average_town(town, stations):
    dict1 = list_dictionaries(risk_level(stations)[0])
    dict2 = list_dictionaries(risk_level(stations)[1])
    dict3 = list_dictionaries(risk_level(stations)[2])
    dict4 = list_dictionaries(risk_level(stations)[3])  
    sum = dict4[town]*4 + dict3[town]*3 + dict2[town]*2 + dict1[town]*1
    return sum/(dict4[town] + dict3[town] + dict2[town] + dict1[town])

def overall_flood_risk(town):
    weighted_average = weighted_average_town(town)
    if weighted_average > 3.5:
        return "Severe"
    if weighted_average < 3.5 and weighted_average > 2.5:
        return "High"
    if weighted_average < 2.5 and weighted_average > 1.5:
        return "Moderate"
    else:
        return "Low" 




def town_list(stations):
    towns = ()
    for MonitoringStation.town in stations:
        if MonitoringStation.town not in towns:
            towns.append(MonitoringStation.town)
    return towns

        

def n_riskiest_towns(N, stations):
    towns = town_list(stations)   
    towns_n_risk = ()
    for town in towns:
        towns_n_risk.append([town, weighted_average_town(town)])
    towns_ordered_by_risk = sorted_by_key(towns_n_risk,1)
    return towns_ordered_by_risk[:N]
    

