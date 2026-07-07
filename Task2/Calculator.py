# Menu Driven Calculator

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b


def show_menu():
    print("\n--- Calculator Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")


def get_numbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b


def main():
    calc = Calculator()

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please try again.")
            continue

        a, b = get_numbers()

        if choice == "1":
            print("Result:",calc.add(a, b))
        elif choice == "2":
            print("Result:",calc.subtract(a, b))
        elif choice == "3":
            print("Result:",calc.multiply(a, b))
        elif choice == "4":
            print("Result:",calc.divide(a, b))


main()
