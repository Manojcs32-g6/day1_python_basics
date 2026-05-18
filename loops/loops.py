num = int(input("Enter a number: "))
print("\nusing for loop\n")
for i in range(1,11):
    print(f"{num} x {i} = {num * i}")

print("\n using while loop")

count = 1
while count <= 10:
    print(f"{num} x {count} = {num * count}")
    count += 1

