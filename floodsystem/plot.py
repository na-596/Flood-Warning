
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
import matplotlib
def plot_water_level_with_fit(station, dates, levels, p):
# Create set of 10 data points on interval (0, 2)  
    x = matplotlib.dates.date2num(dates)
    x2 = x - x[-1]
    y = levels

# Find coefficients of best-fit polynomial f(x) of degree 4
    p_coeff = np.polyfit(x2, y, p)

# Convert coefficient into a polynomial that can be evaluated,
# e.g. poly(0.3)
    poly = np.poly1d(p_coeff)

# Plot original data points
    plt.plot(x2, y, '.')

# Plot polynomial fit at 30 points along interval
    plt.plot(x2, poly(x2))

# Display plot
    plt.axhline(y = station.typical_range[0], color = 'r', linestyle = '-')
    plt.axhline(y = station.typical_range[1], color = 'b', linestyle = ':')
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station.name)
    return plt.show(), x2