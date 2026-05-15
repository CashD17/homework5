# task 7:

age = int(input("Enter your age: "))
card = input("Do you have a Student card? : ")

if age < 18 or card == "yes":
    print("Regular discount.")
elif age >= 60 and card == "no":
    print("Pensioner discount.")
else:
    print("No discount.")

