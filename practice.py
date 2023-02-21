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
from floodsystem.flood import stations_highest_rel_level
from floodsystem.stationdata import update_water_levels
from floodsystem.plot import plot_water_levels
import matplotlib
from floodsystem.analysis import polyfit
from floodsystem.plot import plot_water_level_with_fit
from floodsystem.flood import risk_level
from floodsystem.analysis import getting_list
import time
#Too slow(fastest time is 20 stations in 15s but there are 2220 stations), dictionary doesnt work (town input incorrect)
start_time = time.time()

stations = build_station_list()



def risk_level(stations):
    severe_list = []
    high_list = []
    moderate_list = []
    low_list = []
    level_list = []
    for station in stations:
        dt = 2
        try:
            dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=dt))
        except (ValueError, RuntimeError, TypeError, NameError, KeyError) as e:
            i+=1
            continue
        x = matplotlib.dates.date2num(dates)
        if len(x) > 0:
            x2 = x - x[-1]
            y = levels
            p_coeff = np.polyfit(x2, y, 4)
            poly = np.poly1d(p_coeff)     
            x1 = np.linspace(dt, 15, 40)
            level_list = sorted(poly(x1))
        else:
            continue
        if station.typical_range is None:
            continue
        else:
                f_max = (level_list[-1] - station.typical_range[0]) / (station.typical_range[1] - station.typical_range[0])
                if f_max < 1:
                    low_list.append((station.town))
                elif f_max > 1 and f_max < 2:
                    moderate_list.append((station.town))
                elif f_max > 2 and f_max < 3:
                    high_list.append((station.town))
                else:
                    severe_list.append((station.town))

    return low_list, moderate_list, high_list, severe_list

print(risk_level(stations))

end_time = time.time()
elapsed_time = end_time - start_time

print(f"Elapsed time: {elapsed_time:.2f} seconds")
