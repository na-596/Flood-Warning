# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT
"""This module contains a collection of functions related to
geographical data.
"""

from .utils import sorted_by_key  # noqa
import math

def stations_by_distance(stations, p):
    stations_with_distances = []
    for station in stations:
        R = 6371 # radius of Earth in kilometers
        lat1, lon1 = math.radians(station.y), math.radians(station.x)
        lat2, lon2 = math.radians(p[1]), math.radians(p[0])
        dlat, dlon = lat2-lat1, lon2-lon1
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        distance = R * c
        stations_with_distances.append((station, distance))
    stations_with_distances.sort(key=lambda x: x[1])
    return stations_with_distances
