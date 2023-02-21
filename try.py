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
stations = build_station_list()
def check(station):
    stations = build_station_list()
    for the_station in stations:    
        if the_station.name == station:
            station5 = the_station
            dt = 10
            dates, levels = fetch_measure_levels(station5.measure_id, dt=datetime.timedelta(days=dt))
            x = matplotlib.dates.date2num(dates)
            x2 = x - x[-1]
            y = levels
            p_coeff = np.polyfit(x2, y, 4)
            poly = np.poly1d(p_coeff)     
            x1 = np.linspace(dt, dt+2, 40)
            plt.plot(x2, y, '.')
            plt.plot(x1, poly(x1))
            plt.axhline(y = station5.typical_range[0], color = 'r', linestyle = '-')
            plt.axhline(y = station5.typical_range[1], color = 'b', linestyle = ':')
            plt.xlabel('date')
            plt.ylabel('water level (m)')
            plt.xticks(rotation=45);
            plt.title(station5.name)
            return plt.show()

print(check("Newtown"))