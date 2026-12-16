"""
Calculator class with exception handling
"""
class Calculator:
    def add(self, a, b):
        try:
            return a + b
        except TypeError:
            raise ValueError("Invalid input: both arguments must be numbers.")

    def subtract(self, a, b):
        try:
            return a - b
        except TypeError:
            raise ValueError("Invalid input: both arguments must be numbers.")

    def multiply(self, a, b):
        try:
            return a * b
        except TypeError:
            raise ValueError("Invalid input: both arguments must be numbers.")

    def divide(self, a, b):
        try:
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
            return a / b
        except TypeError:
            raise ValueError("Invalid input: both arguments must be numbers.")

print("MENU:", "1. Add", "2. Subtract", "3. Multiply", "4. Divide", "5. Exit", sep="\n")
calc = Calculator()
while True:
    choice = int(input("Enter choice: "))
    if choice == 5:
        print("Exiting.....")
        exit()
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    match choice:
        case 1:
            result = calc.add(a, b)
            print(f"Result: {result}")
        case 2:
            result = calc.subtract(a, b)
            print(f"Result: {result}")
        case 3:
            result = calc.multiply(a, b)
            print(f"Result: {result}")
        case 4:
            try:
                result = calc.divide(a, b)
                print(f"Result: {result}")
            except ZeroDivisionError as e:
                print(e)
        case default:
            print("Invalid choice")