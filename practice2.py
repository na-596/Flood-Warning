from floodsystem.stationdata import build_station_list



stations = build_station_list()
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
    return riverlist
list = rivers_by_station_number(stations, 6)
N = 2
print(list[-(N+1)][1])