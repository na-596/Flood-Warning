from floodsystem.stationdata import build_station_list
from floodsystem.flood import risk_level
from floodsystem.stationdata import update_water_levels
from floodsystem.flood import list_dictionaries
from floodsystem.flood import overall_flood_risk
from floodsystem.flood import n_riskiest_towns
stations = build_station_list()
update_water_levels(stations)
lists = risk_level(stations[:20])
dict1 = list_dictionaries(lists[0])
dict2 = list_dictionaries(lists[1])
dict3 = list_dictionaries(lists[2])
dict4 = list_dictionaries(lists[3])
Town = input("Please enter a town: ")
print("You entered:", Town)
print("The number of stations of each risk level associated with this town follow")
print("Severe: ", dict4[Town] ,"High: ", dict3[Town] ,"Moderate: ", dict2[Town],"Low: ", dict1[Town])
print("The overall flood risk for this town in the next 15 days is: ", overall_flood_risk(Town))
YN = input("Would you like to know the N towns with the highest risk of flooding? (Answer 'Yes' or 'No') ")
if YN == "Yes":
    N = input("How many towns would you like listed? ")
    if isinstance(N, int):
        print("These are the N riskiest towns at the moment: ", n_riskiest_towns(N, stations))
    else:
        print("Error, input was not an integer value")
elif YN == "No":
    print("How rude I didn't make this code for a laugh")
else:
    print("Error, input was not 'Yes' or 'No")
   