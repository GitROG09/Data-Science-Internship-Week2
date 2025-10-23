# calculator.py

def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Cannot divide by zero!"
    else:
        return "Invalid operator!"

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

print("Result:", calculator(a, b, op))
