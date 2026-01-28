print("=======================================================")
print("Q11: NIGERIAN CURRENCY CONVERTER")
print("=======================================================")

# Ask for inputs
naira = float(input("How much naira do you want to exchange?: ")) # press enter

USD_exch_rate = float(input("What is the dollar exch rate to naira today?: ")) # press enter

GBP_exch_rate = float(input("What is the pounds exch rate to naira today?: ")) # press enter

# Convert naira to dollars
naira_USD_exch = naira * USD_exch_rate

# Convert naira to pounds
naira_GBP_exch = naira * GBP_exch_rate


# convert Dollars to naira
USD_naira_ = float(input("What is the naira exch rate to dollars today?:")) 
USD_to_naira = USD_exch_rate / naira 



# convert Pounds to naira
GBP_naira = float(input("What is the naira exch rate to pounds today?:")) # press enter
GBP_to_naira = GBP_exch_rate / naira 




# print output statement with f"{value:.2f}""
print(f"\n+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"\n\t\tACCESSIBILTY BANK PLC")
print(f"\n+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"\n\t\tExchange Rates")
print(f"\n+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"\nDate\t\t\t\tTime")
print(f"\n08/08\t\t\t\t09:00")
print(f"\n\t\t\tWE BUY AT\t\tWE SELL AT")
print(f"\n $\t\t\t₦{USD_to_naira:,.2f}\t\t₦{naira_USD_exch:,.2f}")
print(f"\n £\t\t\t₦{GBP_to_naira:,.2f}\t\t₦{naira_GBP_exch:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"Naira exchange value:\t${naira:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"Dollar exchange value:\t${naira_USD_exch:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(f"Pounds exchange value:\t£{naira_GBP_exch:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
