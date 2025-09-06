# --- Step 1: Define arithmetic functions ---
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"

# --- Step 2: Main calculator loop ---
def calculator():
    while True:
        try:
            print("\n--- Calculator ---")
            print("Choose an operation:")
            print("1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")
            
            choice = input("Enter choice (1/2/3/4): ")

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                result = add(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")
            elif choice == "2":
                result = subtract(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")
            elif choice == "3":
                result = multiply(num1, num2)
                print(f"Result: {num1} * {num2} = {result}")
            elif choice == "4":
                result = divide(num1, num2)
                print(f"Result: {num1} / {num2} = {result}")
            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")

        # --- Ask if user wants to continue ---
        again = input("Do you want to continue? (yes/no): ").lower()
        if again != "yes":
            print("Exiting calculator. Goodbye!")
            break

# --- Step 3: Run the program ---
if __name__ == "__main__":
    calculator()
