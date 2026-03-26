# demo login system

# stored username and password
correct_username = "admin"
correct_password = "1234"

# user input
username = input("Enter Username: ")
password = input("Enter Password: ")

# checking
if username == correct_username and password == correct_password:
    print("Login Successful ✅")
else:
    print("Invalid Username or Password ❌")