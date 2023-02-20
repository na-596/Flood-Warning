from floodsystem.station import MonitoringStation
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

def risk_level(stations):
    severe_list = []
    high_list = []
    moderate_list = []
    low_list = []
    level_list = []
    for station in stations:
                dt = 2
                dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=dt))
                x = matplotlib.dates.date2num(dates)
                y = levels
                try:
                    p_coeff = np.polyfit(x, y, 4)
                except (ValueError, RuntimeError, TypeError, NameError, KeyError) as e:
                    continue
                poly = np.poly1d(p_coeff)     
                x1 = np.linspace(x[-1]+dt, x[-1]+10, 40)
                level_list = sorted(poly(x1))
                f_max = level_list[39]
                if f_max < 1:
                    low_list.append((station.town))
                elif f_max > 1 and f_max < 2:
                    moderate_list.append((station.town))
                elif f_max > 2 and f_max < 3:
                    high_list.append((station.town))
                else:
                    severe_list.append((station.town))
    return low_list, moderate_list, high_list, severe_list
stations = build_station_list()
print(risk_level(stations[:10]))