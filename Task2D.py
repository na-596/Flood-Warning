# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT

import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.stationdata import build_station_list
from floodsystem.geo import run


if __name__ == "__main__":
    print("*** Task 2D: CUED Part IA Flood Warning System ***")
    run("Cam", 2)
