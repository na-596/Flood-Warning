from floodsystem.stationdata import build_station_list
from floodsystem.geo import rivers_with_station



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

stations = build_station_list()

river = rivers_with_station(stations)

print(len(river), "stations.", "First 10 -", river [:10])




