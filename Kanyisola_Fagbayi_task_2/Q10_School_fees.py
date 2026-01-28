print("======================================================")
print("Q10: SCHOOL FEES BREAKDOWN")
print("======================================================")

# Ask user for school details
student_full_name = str(input("What is your full name: ")) 
institution = str(input("Please Enter the name of your school: "))
tuition_fee = float(input("Enter your tuition fee: ")) 
hostel_fee = float (input("Enter your hostel fee: ")) 
feeding_fee = float(input("Enter your feeding fee: ")) 

# Calculate total amount
total_due = tuition_fee + hostel_fee + feeding_fee

# print output statement
print(f"+++++++++++++++++++++++++++++++++++++++++++++")
print(f"\t {institution}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++")
print(f"\t\tSchool bill")
print(f"+++++++++++++++++++++++++++++++++++++++++++++")
print(f"\nSemester:\t\tSecond semester")
print(f"\nSession:\t\t2025/2026")
print(f"Student Name:\t\t{student_full_name}")
print(f"Tuition Fee(₦):\t\t{tuition_fee:,.2f}")
print(f"Hostel fee(₦):\t\t{hostel_fee:,.2f}")
print(f"Feeding fee(₦):\t\t{feeding_fee:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++")
print(f"Total Amount Due(₦):\t{total_due:,.2f}")
print(f"+++++++++++++++++++++++++++++++++++++++++++++")


