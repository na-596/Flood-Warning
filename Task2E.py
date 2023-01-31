# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT

import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.

stations = build_station_list()
station_name = "Cam"
station_cam = None
for station in stations:
    if station.name == station_name:
        station_cam = station
mydays = 10

import datetime
dt = 10
dates, levels = fetch_measure_levels(station.measure_id, dt=datetime.timedelta(days=dt))

for date, level in zip(dates, levels):
        print(date, level)