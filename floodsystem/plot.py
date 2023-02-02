from .utils import sorted_by_key  # noqa
from haversine import haversine, Unit
from floodsystem.stationdata import build_station_list
import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.stationdata import build_station_list
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import numpy as np
import matplotlib.pyplot as plt
stations = build_station_list()
def plot_water_levels(station, dates, levels):
    t = dates
    level = levels
    mystat = None
    for the_station in stations:
        if the_station.name == station:
            mystat = the_station
    plt.plot(t, level)
    plt.axhline(y = mystat.typical_range[0], color = 'r', linestyle = '-')
    plt.axhline(y = mystat.typical_range[1], color = 'b', linestyle = ':')
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station)
    plt.tight_layout()
    return plt.show()

def plot_water_level_with_fit(dates, levels, p):
    x = dates
    y = levels
    p_coeff = np.polyfit(x, y, p)
    poly = np.poly1d(p_coeff)
    plt.plot(x, y, '.')
    x1 = np.linspace(x[0], x[-1], 30)
    plt.plot(x1, poly(x1))
    return plt.show()