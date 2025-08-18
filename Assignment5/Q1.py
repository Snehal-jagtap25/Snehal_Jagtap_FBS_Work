# Program to  Login with 3 attempts
correct_id = "admin"
correct_password = "1234"

for attempt in range(3):
    userid = input("Enter User ID: ")
    password = input("Enter Password: ")

    if userid == correct_id and password == correct_password:
        print("Login Successful!")
        break
    else:
        print(f"Invalid credentials. Attempts left: {2 - attempt}")
else:
    print("Too many failed attempts. Program terminated.")
