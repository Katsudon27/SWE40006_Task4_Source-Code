# Adds 2 numbers
def add(a, b):
    return a + b

# Subtract the second number from the first number
def subtract(a, b):
    return a - b

# Multiply 2 numbers
def multiply(a, b):
    return a * b

# Divide the first number by the second number
def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    while True:
        # Prompt for user inputs
        print("\nEnter two numbers (or 'e' to exit):")
        num1_input = input("First number: ")
        if num1_input.lower() == 'e':
            print("Exiting calculator. Goodbye!")
            break
        num2_input = input("Second number: ")
        if num2_input.lower() == 'e':
            print("Exiting calculator. Goodbye!")
            break
        
        # Validate user inputs
        try:
            num1 = float(num1_input)
            num2 = float(num2_input)
        except ValueError:
            print("Invalid input! Please enter numeric values.")
            continue

        print("\nChoose operation:")
        print("1: Add")
        print("2: Subtract")
        print("3: Multiply")
        print("4: Divide")
        op = input("Enter choice (1-4): ")

        # Perform math operations based on user input
        if op == '1':
            result = add(num1, num2)
        elif op == '2':
            result = subtract(num1, num2)
        elif op == '3':
            result = multiply(num1, num2)
        elif op == '4':
            result = divide(num1, num2)
        else:
            print("Invalid choice! Try again.")
            continue

        print(f"Result: {result}")

if __name__ == "__main__":
    calculator()
