import addition
import subtraction
import multiplication
import division

while True:
    print("\n----- Simple Calculator -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        num1 = int(input("Please enter num1: "))
        num2 = int(input("Please enter num2: "))
        print("Result:", addition(num1, num2))

    elif choice == 2:
        num1 = int(input("Please enter num1: "))
        num2 = int(input("Please enter num2: "))
        print("Result:", subtraction(num1, num2))

    elif choice == 3:
        num1 = int(input("Please enter num1: "))
        num2 = int(input("Please enter num2: "))
        print("Result:", multiplication(num1, num2))

    elif choice == 4:
        num1 = int(input("Please enter num1: "))
        num2 = int(input("Please enter num2: "))
        print("Result:", division(num1, num2))

    elif choice == 5:
        print("Calculator Off")
        break

    else:
        print("Invalid choice, please try again!")