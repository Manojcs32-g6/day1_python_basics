a = int(input("Enter number: "))
b = int(input("Enter number: "))
operations = input("Enter operation: ")
if operations == "+":
    print(f"result: {a + b}")
elif operations == "-":
     print(f"result: {a - b}")
elif operations == "/":
     if b != 0:
        print(f"result: {a / b}")
     else:
          print("cannot divide with zero")
     
elif operations == "*":
     print(f"result: {a * b}")
else:
     print("enter correct operations")