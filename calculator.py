print("SIMPLE CALCULATOR")
print("Enter +, -, *, / to calculate or x to exit.")

while True:
    operator = input("Operation (+, -, *, /, x): ").strip()
    if operator.lower() == 'x':
        print("Goodbye!")
        break

    if operator not in ['+', '-', '*', '/']:
        print("Invalid operation. Try again.")
        continue

    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if operator == '+':
        result = a + b
    elif operator == '-':
        result = a - b
    elif operator == '*':
        result = a * b
    else:
        if b == 0:
            print("Error: Division by zero.")
            continue
        result = a / b

    print("Result:", result)
