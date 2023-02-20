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
stations = build_station_list()
def highest_value(station_name):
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
                x1 = np.linspace(x[-1]+dt, x[-1]+10, 40)
                plt.plot(x1, poly(x1))
                plt.axhline(y = station.typical_range[0], color = 'r', linestyle = '-')
                plt.axhline(y = station.typical_range[1], color = 'b', linestyle = ':')
                return plt.show()
update_water_levels(stations)
stations2 = stations_highest_rel_level(stations,1)
highest_level_stations = [x[0] for x in stations2]
i = 0
while i < len(highest_level_stations):
    x = highest_level_stations[i]
    station = None
    for the_station in stations:
        if the_station.name == x:
            station = the_station

    dt = 2
    try:
        dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=dt))
    except (ValueError, RuntimeError, TypeError, NameError, KeyError) as e:
        print(f"Skipping station {x}. Error: {e}")
        i+=1
        continue
    print(highest_value(station.name))
    i+=1


