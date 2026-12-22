# Welcome to the tip calculator!
# What was the total bill? $124.56
# What percentage tip would you like to give? 10, 12, or 15? 12
# How many people to split the bill? 7
# Each person should pay: $19.93  

print("Welcome to the tip calculator!")

total_bill = float(input("What was the total bill? $"))
tip_percentage = int(input("What percentage tip would you like to give? 10, 12, or 15?"))
total_people = int(input("How many people to split the bill?"))

tip = total_bill * tip_percentage / 100
total_bill_with_tip = total_bill + tip
each_person_should_pay = round(total_bill_with_tip / total_people, 2)     
print(f"Each person should pay: ${each_person_should_pay:.2f}")