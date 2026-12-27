def retrieve_positive_number():
    while True:
        try:
            num = int(input("Enter a positive number: "))
            if num > 0:
                return num
            else:
                print("The number must be positive.")
        except ValueError:
            print("That wasn't a number!")

# Call the function once, store the result, and print it
valid_number = retrieve_positive_number()
print(valid_number)
