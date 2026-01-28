print("================================================")
print("Q4: FAVORITE NIGERIAN DISH USING ESCAPE SEQUENCE")
print("================================================")
# print request statement
nig_dish = (input("What is the most popular Nigerian dish?: ")) # press enter
state_nig_dish = input("What state is most popular for this dish?: ")
# print output statement using Newline and tab space
print(f"Category\t|\tDish\t\t|\tState\n"
f"----------------|-----------------------|--------------------\n"
f"Most popular\t|\t{nig_dish}\t\t|\t{state_nig_dish}\n")