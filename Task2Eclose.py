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
stations = build_station_list()
def plot_water_levels(station, dt):
    station_cam = None
    for the_station in stations:
        if the_station.name == station:
            station_cam = the_station

    dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))

    t = dates
    level = levels

    plt.plot(t, level)
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station_cam.name)
    plt.tight_layout()
    return plt.show()

plot_water_levels("Whaddon", 5)