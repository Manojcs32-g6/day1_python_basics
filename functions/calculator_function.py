def calculator(a, b, operator):
    if operator == "*":
        print(f"{a} * {b} = {a * b}")
    elif operator == "+":
        print(f"{a} + {b} = {a + b}")
    elif operator == "-":
        print(f"{a} - {b} = {a - b}")
    elif operator == "/":
        if b == 0:
            print("Error: Division by zero")
        else:
            print(f"{a} / {b} = {a / b}")
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
operator = input("Enter operator (+, -, *, /): ")

calculator(a, b, operator)