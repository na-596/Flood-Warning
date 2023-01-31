# Copyright (C) 2018 Garth N. Wells
#
# SPDX-License-Identifier: MIT
"""This module contains a collection of functions related to
geographical data.
"""
from .utils import sorted_by_key  # noqa
from haversine import haversine, Unit
from floodsystem.stationdata import build_station_list
import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.stationdata import build_station_list
import matplotlib.pyplot as plt
from datetime import datetime, timedelta


def stations_by_distance(stations, p):
    stations_with_distances = []
    for station in stations:
        distance = haversine(station.coord, p)
        stations_with_distances.append((station.name, distance))
    stations_with_distances = sorted_by_key(stations_with_distances,1)
    return stations_with_distances




def stations_within_radius(stations, centre, r):
    stations_in_radius = []
    for station in stations:
        if haversine(station.coord, centre) < r:
            stations_in_radius.append(station.name)
    stations_in_radius = sorted(stations_in_radius)
    return stations_in_radius


def rivers_with_station(stations):
    rivers_with_stations = {}
    for station in stations:
        river = station.river
        if river in rivers_with_stations:
            rivers_with_stations[river] += 1
        else:
            rivers_with_stations[river] = 1
    rivers = rivers_with_stations
    riverlist = list(rivers.items())
    rivernamelist = [x[0] for x in riverlist]
    rivernamelist.sort()
    return rivernamelist

def stations_by_river(river_input):
    stations_on_river = []
    stations = build_station_list()
    for station in stations:
        if river_input == station.river:
            stations_on_river.append([station.name])
        stations_on_river.sort()
    return stations_on_river



def rivers_by_station_number(stations, N):
    rivers_with_stations = {}
    for station in stations:
        river = station.river
        if river in rivers_with_stations:
            rivers_with_stations[river] += 1
        else:
            rivers_with_stations[river] = 1
    rivers = rivers_with_stations
    riverlist = list(rivers.items())
    riverlist = sorted(riverlist, key=lambda x:x[0])
    riverlist = sorted(riverlist, key=lambda x:x[1], reverse=True)  
    for rivers in riverlist:
        if riverlist[N-1][1] == riverlist[N][1]:
            N += 1
        else:
            return riverlist[:N]


def plot_water_levels(station, dates, levels):
    t = dates
    level = levels

    plt.plot(t, level)
    plt.xlabel('date')
    plt.ylabel('water level (m)')
    plt.xticks(rotation=45);
    plt.title(station)
    plt.tight_layout()
    return plt.show()
