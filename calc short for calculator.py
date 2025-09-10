def binary_calculator():
    while True:  # Loop until user quits
        # Input two binary numbers
        bin1 = input("Enter the first binary number: ")
        bin2 = input("Enter the second binary number: ")

        # Convert to integers (base 2)
        try:
            num1 = int(bin1, 2)
            num2 = int(bin2, 2)
        except ValueError:
            print("Invalid binary number! Try again.\n")
            continue

        # Choose operation
        print("\nChoose operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "1":
            result = num1 + num2
            print("Result (binary):", bin(result)[2:], " | (decimal):", result)
        elif choice == "2":
            result = num1 - num2
            print("Result (binary):", 
                  bin(result)[2:] if result >= 0 else "-" + bin(abs(result))[2:], 
                  " | (decimal):", result)
        elif choice == "3":
            result = num1 * num2
            print("Result (binary):", bin(result)[2:], " | (decimal):", result)
        elif choice == "4":
            if num2 == 0:
                print("Error: Division by zero!")
            else:
                result = num1 // num2  # integer division
                print("Result (binary):", bin(result)[2:], " | (decimal):", result)
        else:
            print("Invalid choice!")

        # Ask if the user wants to reset
        again = input("\nDo you want to calculate again? (y/n): ").lower()
        if again != "y":
            print("Kill yourself")
            break

# Run the calculator
binary_calculator()
