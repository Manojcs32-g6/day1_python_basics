correct_password = "Password123"
password = ""
while password != correct_password:
    password = input("Enter password: ")
    if password != correct_password:
        print("Wrong password")
print("Access granted")