from floodsystem.geo import build_station_list
from floodsystem.datafetcher import fetch_measure_levels
from datetime import datetime, timedelta
from floodsystem.plot import plot_water_levels
stations = build_station_list


x = "Cam"
station_cam = None
for the_station in stations:
     if the_station.name == x:
          station_cam = the_station

dt = 10

dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))

plot_water_levels(x, dates, levels)