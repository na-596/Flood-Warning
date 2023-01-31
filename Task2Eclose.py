
import datetime
from floodsystem.stationdata import build_station_list
import dateutil.parser
import requests
stations = build_station_list()
from floodsystem.datafetcher import fetch_measure_levels
import matplotlib.pyplot as plt

station_name = "Cam"

station_cam = None
for station in stations:
    if station.name == station_name:
        station_cam = station

dt = 10
dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))

t = dates
level = levels

plt.plot(t, level)
plt.xlabel('date')
plt.ylabel('water level (m)')
plt.xticks(rotation=45);
plt.title("Station A")
plt.tight_layout()
plt.show()
