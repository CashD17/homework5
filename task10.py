# task 10:

age_human = int(input("Enter your age: "))
weight = int(input("Enter your weight: "))

if age_human < 10:
    if weight < 20:
        print("skinny.")
    elif weight >= 20 and weight <= 40:    
        print("fit.")
    elif weight > 40:
        print("overweight.")
if age_human >= 10 and age_human <= 17:
    if weight < 40:
        print("skinny.")
    elif weight >= 40 and weight <= 65:    
        print("fit.")
    elif weight > 65:
        print("overweight.")
if age_human >= 18:
    if weight < 50:
        print("skinny.")
    elif weight >= 50 and weight <= 90:    
        print("fit.")
    elif weight > 90:
        print("overweight.")