import datetime

from floodsystem.datafetcher import fetch_measure_levels
from floodsystem.datafetcher import fetch_measure_levels
import datetime
import json
import os
from floodsystem.stationdata import build_station_list
import dateutil.parser
import requests
stations = build_station_list()

# Station name to find
station_name = "Cam"

# Find station
station_cam = None
for station in stations:
    if station.name == station_name:
        station_cam = station


print(station_cam)


def fetch(url):
    """Fetch data from url and return fetched JSON object"""
    r = requests.get(url)
    data = r.json()
    return data

def fetch_measure_levels(measure_id, dt):
    """Fetch measure levels from latest reading and going back a period
    dt. Return list of dates and a list of values.

    """

    # Current time (UTC)
    now = datetime.datetime.utcnow()

    # Start time for data
    start = now - dt

    # Construct URL for fetching data
    url_base = measure_id
    url_options = "/readings/?_sorted&since=" + start.isoformat() + 'Z'
    url = url_base + url_options

    # Fetch data
    data = fetch(url)

    # Extract dates and levels
    dates, levels = [], []
    for measure in data['items']:
        # Convert date-time string to a datetime object
        d = dateutil.parser.parse(measure['dateTime'])

        # Append data
        dates.append(d)
        levels.append(measure['value'])

    return dates, levels

results = fetch_measure_levels(station_cam.measure_id, 10)

print(results)

