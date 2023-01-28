from floodsystem.stationdata import update_water_levels
def stations_level_over_threshold(stations, tol):
    update_water_levels(stations)
    stations_level_over = []
    for station in stations:
        if station.typical_range_consistent == True and station.relative_water_level >  tol:
                stations_level_over_threshold.append((station, station.relative_water_level))
    

    return stations_level_over
