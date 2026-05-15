# task 9:

age_person = int(input("Enter your age: "))
heart_rate = int(input("Enter your heart rate: "))

if age_person < 30 and heart_rate < 140:
    print("Exercise twin.")
elif age_person >= 30 and heart_rate < 170:    
    print("Rest brochacho.")
else:
    print("healthy fr.") 

