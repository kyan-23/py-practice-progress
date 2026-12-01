def calculate_area(side_length = 10):
    area = side_length ** 2
    print("The area of a square with the side of length " + str(side_length) + " is " + str(area) + ".")
    

side_length = int(input(print("Enter a side length: ")))

if side_length <= 0:
    calculate_area()
else:
    calculate_area(side_length)