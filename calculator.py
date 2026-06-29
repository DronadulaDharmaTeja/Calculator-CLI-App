from utils import sqrt_val, power_val

# Arithmetic functions
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

def main():
    result = None
    while True:
        choice = input("Select operation (+, -, *, /, power, sqrt, exit): ").lower()
        if choice == 'exit': break
        try:
            x = result if result is not None else float(input("Enter first number: "))
            if choice not in ['sqrt']:
                y = float(input("Enter second number: "))
            
            # Perform calculation
            if choice == '+':
                result = add(x, y)
            elif choice == '-':
                result = subtract(x, y)
            elif choice == '*':
                result = multiply(x, y)
            elif choice == '/':
                result = divide(x, y)
            elif choice == 'power':
                result = power_val(x, y)
            elif choice == 'sqrt':
                result = sqrt_val(x)
            else:
                print("Invalid operation.")
                continue
            
            # Final formatting logic
            if isinstance(result, float) and result.is_integer():
                print(f"Result: {int(result)}")
            else:
                print(f"Result: {result}")
        except ValueError:
            print("Invalid input.")

if __name__ == "__main__":
    main()