def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result:", add(n1, n2))
elif op == "-":
    print("Result:", subtract(n1, n2))
elif op == "*":
    print("Result:", multiply(n1, n2))
elif op == "/":
    print("Result:", divide(n1, n2))
else:
    print("Invalid operator")
