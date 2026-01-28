print("=============================================================")
print("Q5: DAILY MARKET REPORT")
print("=============================================================")
# Add input Statement
market_name = str(input("Analyst: What is the name of the Market?: ")) # press enter

no_of_traders = input(f"How many traders are in {market_name}: ") # press enter

daily_generated_revenue = float(input("Analyst: How much is the estimated daily generated revenue in the Mushin Market: ")) # press enter

# Display output
print(f"{market_name}\n")
print(f"{no_of_traders}\n")
print(f"{daily_generated_revenue:,.2f}\n")

# Print response statement using f-string with commas
print(f"The report is about a survey carried out on a market in Lagos called {market_name}.\n"
f"{market_name} market has an estimated number of {no_of_traders} traders,\n"
f"The market generates a daily revenue of about ₦{daily_generated_revenue:,.2f}.\n")

