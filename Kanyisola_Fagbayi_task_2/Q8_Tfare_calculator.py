print("============================================================")
print("Q8: TRANSPORT FARE CALCULATOR")
print("============================================================")
# Ask for inputs
dist_in_km = (input("What is the distance to Heathrow: ")) # press enter

fare_per_km_gbp = (input("What is the base fare: ")) # press enter

# Calculate the total fare
total_fare = dist_in_km * fare_per_km_gbp

# print output statement with f"{value:.2f}""
print(f"To estimate the total cost of the trip, multiply the distance which is {dist_in_km}km by the base fare (${fare_per_km_gbp}). Total fare is {total_fare:.2f}GBP")