from floodsystem.geo import build_station_list
from floodsystem.datafetcher import fetch_measure_levels
from datetime import datetime, timedelta
from floodsystem.plot import plot_water_levels
import datetime
from floodsystem.plot import plot_water_level_with_fit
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

stations = build_station_list()
update_water_levels(stations)
stations2 = stations_highest_rel_level(stations,5)
highest_level_stations = [x[0] for x in stations2]
i = 0
while i < len(highest_level_stations):
    x = highest_level_stations[i]
    station_cam = None
    for the_station in stations:
        if the_station.name == x:
            station_cam = the_station

    dt = 2
    try:
        dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))
        x = matplotlib.dates.date2num(dates)
    except (ValueError, RuntimeError, TypeError, NameError, KeyError) as e:
        print(f"Skipping station {x}. Error: {e}")
        i+=1
        continue
    i+=1
    plot_water_level_with_fit(x, levels, 4)