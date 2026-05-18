def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
        print("Factorial: ",result)
num = int(input("enter a number: "))
factorial(num)
