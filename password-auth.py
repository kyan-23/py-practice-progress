print("Password Authentication Program")
num_attempts = 3

for i in range(3):
    password = "sin"
    print()
    text = input("Enter your Password: ")
    if str(text) != str(password):
        print("Incorrect Password. You have " + str(num_attempts - 1) + " left. Please try again.")
    else:
        print("Correct Password! Access granted.")
        break