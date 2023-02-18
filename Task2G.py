from floodsystem.stationdata import build_station_list
from floodsystem.flood import risk_level
from floodsystem.stationdata import update_water_levels
from floodsystem.flood import list_dictionaries
from floodsystem.flood import overall_flood_risk
stations = build_station_list()
update_water_levels(stations)
lists = risk_level(stations)
dict1 = list_dictionaries(lists[0])
dict2 = list_dictionaries(lists[1])
dict3 = list_dictionaries(lists[2])
dict4 = list_dictionaries(lists[3])
Town = input("Please enter a town: ")
print("You entered:", Town)
print("The number of stations of each risk level associated with this town follow")
print("Severe: ", dict4[Town] ,"High: ", dict3[Town] ,"Moderate: ", dict2[Town],"Low: ", dict1[Town])
print("The overall flood risk for this town in the next 15 days is: ", overall_flood_risk(Town))
