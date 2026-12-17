def add(num1, num2):
    result = num1 + num2
    print(str(num1) + " + " + str(num2) + " = " + str(result))

def subtract(num1, num2):
    result = num1 - num2
    print(str(num1) + " - " + str(num2) + " = " + str(result))

def multiply(num1, num2):
    result = num1 * num2
    print(str(num1) + " * " + str(num2) + " = " + str(result))

def get_num():
    return int(input("Enter a number: "))

def execute_op():
    num1 = get_num()
    num2 = get_num()
    op = input("Choose an operation (add, subtract, multiply): ")
    
    if op == "add":
        add(num1, num2)
    elif op == "subtract":
        subtract(num1, num2)
    elif op == "multiply":
        multiply(num1, num2)
    else:
        print("Invalid operation chosen!")

execute_op()