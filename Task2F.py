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
from floodsystem.geo import plot_water_levels

stations = build_station_list()
update_water_levels(stations)
stations2 = stations_highest_rel_level(stations,5)
highest_level_stations = [x[1] for x in stations2]
station_cam = None
for the_station in stations:
    if the_station.name == highest_level_stations[1]:
        station_cam = the_station
dt = 10
dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))
# Create set of 10 data points on interval (0, 2)
x = np.linspace(0, 2, 10)
y = levels

# Find coefficients of best-fit polynomial f(x) of degree 4
p_coeff = np.polyfit(x, y, 4)

# Convert coefficient into a polynomial that can be evaluated,
# e.g. poly(0.3)
poly = np.poly1d(p_coeff)

# Plot original data points
plt.plot(x, y, '.')

# Plot polynomial fit at 30 points along interval
x1 = np.linspace(x[0], x[-1], 30)
plt.plot(x1, poly(x1))

# Display plot
plt.show()