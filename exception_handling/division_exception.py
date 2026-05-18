try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))

    result = num1/num2
    print("Result: ",result)
except ZeroDivisionError:
    print("cannot divide with zero")
except ValueError:
    print("Invalid input")
finally:
    print("Program completed")
