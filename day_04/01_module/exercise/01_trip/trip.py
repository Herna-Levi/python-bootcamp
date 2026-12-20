# TODO: Import km_to_miles and liters_per_100_km from converter
from multiprocessing.spawn import import_main_path

from converter import km_to_miles,liters_per_100_km

distance = 250
fuel = 20


distance_miles = km_to_miles(distance)
print(f"{distance_miles} km is {distance_miles} miles")


fuel_use = liters_per_100_km(distance,fuel)
print(f"Fuel use: {fuel_use} liters per 100 km")

if __name__ == "__main__":
    main()


# TODO: Print "250 km is 155.4 miles"
# TODO: Print "Fuel use: 8.0 L per 100 km"
