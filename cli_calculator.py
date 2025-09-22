# CLI calculator 
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y

def modulo(x, y):
    if y == 0:
        return "Error: Modulo by zero is not allowed."
    return x % y

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def calculator():
    print("Welcome to the CLI Calculator!")
    result = None

    while True:
        print("\nMenu:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulo (%)")
        print("6. Exit")

        choice = input("Choose an operation (1-6): ")

        if choice == '6':
            print("Exiting Calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4', '5']:
            if result is None:
                num1 = get_number("Enter first number: ")
            else:
                print(f"Previous result = {result}")
                use_prev = input("Use previous result as first number? (y/n): ").lower()
                if use_prev == 'y':
                    num1 = result
                else:
                    num1 = get_number("Enter first number: ")

            num2 = get_number("Enter second number: ")

            if choice == '1':
                result = add(num1, num2)
            elif choice == '2':
                result = subtract(num1, num2)
            elif choice == '3':
                result = multiply(num1, num2)
            elif choice == '4':
                result = divide(num1, num2)
            elif choice == '5':
                result = modulo(num1, num2)

            print(f"Result: {result}")
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    calculator()