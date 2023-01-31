print("nice")

def stations_highest_rel_level(stations, N):
    stations_by_relative_level = []
    for station in stations:
        if station.relative_water_level() is not None:
            stations_by_relative_level.append((station.name, station.relative_water_level()))
    stations_by_relative_level = sorted_by_key(stations_by_relative_level,1)
    stations_by_relative_level = stations_by_relative_level[:N]
    return stations_by_relative_level