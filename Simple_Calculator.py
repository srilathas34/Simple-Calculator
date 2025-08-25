#This function adds the two numbers.
def add(x,y): 
    return x+y
#This function subtracts the two numbers.
def subtract(x,y):
    return x-y
#This function multiplies the two numbers.
def multiply(x,y):
    return x*y
#This function divides the x by y.
def divide(x,y):
    #Handles Division by zero error.
    if y==0:
        return"Division by Zero Error"
    return x/y
    
#This function selects appropriate arithmetic operation based on user input.
def calculate_choice(x, y, choice):
    OPERATIONS = {
        '1': ('+', add),
        '2': ('-', subtract),
        '3': ('*', multiply),
        '4': ('/', divide),
    }
    symbol, func = OPERATIONS[choice]
    return symbol, func(x, y)

#Main function to run the calculator program.
def main():
    print("--- Simple Calculator ---")
    #Loop to continuously run the calculator until the user chooses to exit.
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

        #Handle potential ValueError if the user enters non-numeric input."
            x = float(input("Enter the first number: "))
            y = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        symbol, result = calculate_choice(x, y, choice)
        print(f"Result: {x} {symbol} {y} = {result}")
        #Check if the user wants to exit.
        if input("Do you want to perform another calculation? (yes/no): ").lower().startswith('n'):
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
