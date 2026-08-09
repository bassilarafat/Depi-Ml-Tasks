while True:
    print("\nBasic Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Choose an operation: ")

    if choice == "5":
        print("Thank you")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice")
        continue

    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Please enter valid numbers")

    if choice == "1":
        result = num1 + num2
        print("The result is:", result)

    elif choice == "2":
        result = num1 - num2
        print("The result is:", result)

    elif choice == "3":
        result = num1 * num2
        print("The result is:", result)

    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            result = num1 / num2
            print("The result is:", result)

    again = input("Do you want another calculation? yes/no: ")

    if again.lower() != "yes":
        print("Thank you")
        break