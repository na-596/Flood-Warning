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
def plot_water_level_with_fit(station, dates, levels, p):
# Create set of 10 data points on interval (0, 2)  
    x = matplotlib.dates.date2num(dates)
    y = levels

# Find coefficients of best-fit polynomial f(x) of degree 4
    p_coeff = np.polyfit(x, y, p)

# Convert coefficient into a polynomial that can be evaluated,
# e.g. poly(0.3)
    poly = np.poly1d(p_coeff)

# Plot original data points
    plt.plot(x, y, '.')

# Plot polynomial fit at 30 points along interval
    plt.plot(x, poly(x))

# Display plot
    plt.axhline(y = station.typical_range[0], color = 'r', linestyle = '-')
    plt.axhline(y = station.typical_range[1], color = 'b', linestyle = ':')
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station.name)
    return plt.show()


stations = build_station_list()
update_water_levels(stations)
stations2 = stations_highest_rel_level(stations,5)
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
    print(plot_water_level_with_fit(station, dates, levels, 4))
    i+=1
