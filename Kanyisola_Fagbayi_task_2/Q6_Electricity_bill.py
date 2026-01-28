print("=========================================================")
print("Q6: ELECTRICITY BILL FORMATTER")
print("=========================================================")
#Ask for input
customers_full_name = input("Enter your full name: ") # press enter
units_consumed = float(input("Enter the units consumed: "))
cost_per_unit = int(input("Enter the cost per unit: "))


# Prorate the bill
vat = 75/100 * cost_per_unit * units_consumed
total_bill = units_consumed * cost_per_unit + vat
month = "June-July 2025"

# print output statement with Newlines
print("===================================")
print("\tElectricity bill")
print("===================================")
print(f"Month:\t\t{month}\n")
print(f"Customer ID:\t{customers_full_name}\n")
print(f"Units consumed:\t{units_consumed}\n")
print(f"Rate(₦):\t{cost_per_unit}\n")
print(f"VAT(₦):\t\t{vat:,.2f}")
print("===================================")
print("Amount Due(₦):\t", (f"{total_bill:,.2f}"))
print("===================================")