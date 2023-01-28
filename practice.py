from floodsystem.stationdata import build_station_list



stations = build_station_list()

def getting_rivers(stations):
    newstations = []
    for station in stations:
        newstations.append([station.river])
    return newstations

myrivers = getting_rivers(stations)
print(myrivers, len(myrivers))



moststations = sorted_by_key(moststations,1)