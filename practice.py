from floodsystem.geo import build_station_list
from floodsystem.datafetcher import fetch_measure_levels
from datetime import datetime, timedelta
stations = build_station_list


station_cam = None
mysat = "Cam"
for the_station in stations:
     if the_station.name == mysat:
          station_cam = the_station

dt = 10
dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))

print(dates, levels)