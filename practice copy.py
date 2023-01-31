import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.stationdata import build_station_list
from floodsystem.geo import run


def test(name, days):
    stations = build_station_list()
    station_name = name
    station_cam = None
    for station in stations:
        if station.name == station_name:
            station_cam = station
            break
    if not station_cam:
        print("Station {} could not be found".format(station_name))
        return
    dt = days
    dates, levels = fetch_measure_levels(station_cam.measure_id, dt=datetime.timedelta(days=dt))

    data = []
    for date, level in zip(dates, levels):
        data.append((date, level))
    return data

result = test("Cam", 1)
for item in result:
    print(item)





