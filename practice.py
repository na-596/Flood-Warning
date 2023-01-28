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
    for rivers in riverlist:
        if rivers[-N][1] == rivers[-(N+1)][1]:
            N += 1
        else:
            return riverlist[-(N):]
list = rivers_by_station_number(stations, 6)
print(list)




