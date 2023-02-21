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



def risk_level(station):
    severe_list = []
    high_list = []
    moderate_list = []
    low_list = []
    level_list = []
    stations = build_station_list()
    for the_station in stations:    
        if the_station.name == station:
            station5 = the_station
            dt = 2
            dates, levels = fetch_measure_levels(station5.measure_id, dt=datetime.timedelta(days=dt))
            x = matplotlib.dates.date2num(dates)
            x2 = x - x[-1]
            y = levels
            p_coeff = np.polyfit(x2, y, 4)
            poly = np.poly1d(p_coeff)     
            x1 = np.linspace(dt, 15, 40)
            level_list = sorted(poly(x1))

            f_max = (level_list[-1] - station5.typical_range[0]) / (station5.typical_range[1] - station5.typical_range[0])
            if f_max < 1:
                return "There is low risk at", station5.town
            elif f_max > 1 and f_max < 2:
                return "There is moderate risk at", station5.town
            elif f_max > 2 and f_max < 3:
                return "There is high risk at", station5.town
            else:
                return "There is severe risk at", station5.town 


stations = build_station_list()
update_water_levels(stations)
stations2 = stations_highest_rel_level(stations,5)
highest_level_stations = [x[0] for x in stations2]

i = 0
while i < len(highest_level_stations):
    print(risk_level(highest_level_stations[i]))
    i+=1



end_time = time.time()
elapsed_time = end_time - start_time

print(f"Elapsed time: {elapsed_time:.2f} seconds")