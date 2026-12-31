print("Welcome to the Roller Coaster")
height = int(input("What is your height in cm? "))
if height >= 120:
    print("You can ride the Roller Coaster")
    age = int(input("What is your age? "))
    if age < 12:
        print("You need to pay $5")
    elif age <= 18:
        print("You need to pay $7")
    else:
        print("You need to pay $12")
else:
    print("You cannot ride the Roller Coaster")