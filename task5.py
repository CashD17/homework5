# task 5:   

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1 > 0 and num2 > 0:
    print("Both Positive.")
elif num1 > 0 and num2 < 0:
    print("Positive and Negative.")
elif num1 < 0 and num2 < 0:
    print("Both Negative.")
