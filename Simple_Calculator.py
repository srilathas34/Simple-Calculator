def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    if y==0:
        return"Division by Zero Error"
    return x/y

def calculate_choice(x, y, choice):
    OPERATIONS = {
        '1': ('+', add),
        '2': ('-', subtract),
        '3': ('*', multiply),
        '4': ('/', divide),
    }
    symbol, func = OPERATIONS[choice]
    return symbol, func(x, y)

def main():
    print("--- Simple Calculator ---")
    while True:
        print("\nChoose operation:")
        print("1. Add (+)\n2. Subtract (-)\n3. Multiply (*)\n4. Divide (/)\n5. Exit")
        choice = input("Enter choice (1/2/3/4/5): ")

        if choice == '5':
            print("Goodbye!")
            break

        if choice not in ('1', '2', '3', '4'):
            print("Invalid choice. Please try again.")
            continue

        try:
            x = float(input("Enter the first number: "))
            y = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        symbol, result = calculate_choice(x, y, choice)
        print(f"Result: {x} {symbol} {y} = {result}")

        if input("Do you want to perform another calculation? (yes/no): ").lower().startswith('n'):
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
