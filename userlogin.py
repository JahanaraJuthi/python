username = "admin"
password = "1234"
user = input("Enter user name: ")
user_pass = input("Enter your password: ")

if(user == username) and (password == user_pass):
    print("successfully login!")
else:
    print("Incorrect password! please try again")
