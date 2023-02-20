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
import matplotlib
def polyfit(dates, levels, p):
    x = matplotlib.dates.date2num(dates)
    y = levels
    p_coeff = np.polyfit(x - x[-1], y, p)
    poly = np.poly1d(p_coeff)
    print(poly)
    print("d0:", x[1] - x[2])

def getting_list(station):
    dt = 2
    dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=dt))
    x = matplotlib.dates.date2num(dates)
    x2 = x - x[-1]
    y = levels
    p_coeff = np.polyfit(x2, y, 3)
    poly = np.poly1d(p_coeff)     
    x1 = np.linspace(dt, 15, 10)  
    level_list = np.sort(poly(x1))
    return level_list