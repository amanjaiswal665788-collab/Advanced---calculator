"""
CLI Calculator
Author: Aman Jaiswal
Description: A simple command-line calculator built using Python.
"""

def get_number(prompt):
    """
    Safely get a float number from user input.
    Keeps asking until valid input is entered.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print(" Invalid input! Please enter a valid number.")


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b


def show_menu():
    print("\n" + "=" * 30)
    print("       CLI CALCULATOR")
    print("=" * 30)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    print("=" * 30)


def main():
    while True:
        show_menu()
        choice = input("Select an option (1-5): ")

        if choice == "5":
            print(" Thank you for using CLI Calculator!")
            break

        if choice not in ("1", "2", "3", "4"):
            print(" Invalid choice! Please select between 1-5.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        try:
            if choice == "1":
                result = add(num1, num2)
                operation = "+"
            elif choice == "2":
                result = subtract(num1, num2)
                operation = "-"
            elif choice == "3":
                result = multiply(num1, num2)
                operation = "*"
            elif choice == "4":
                result = divide(num1, num2)
                operation = "/"

            print(f"\n Result: {num1} {operation} {num2} = {result}")

        except ZeroDivisionError as e:
            print(f" Error: {e}")


if __name__ == "__main__":
    main()


  

