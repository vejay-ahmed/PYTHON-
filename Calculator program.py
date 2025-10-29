number1=float(input("Enter number 1"))
number2=float(input("Enter number 2"))
operation=input("Enter operation (+, -, *, /): ")   
if operation == "+":
    result = number1 + number2
    print("number1 + number2 = ", result)
elif operation == "-":
    result = number1 - number2
    print("The result is:", result)
elif operation == "*":
    result = number1 * number2
    print("The result is:", result)
elif operation == "/":
    if number2 != 0:
        result = number1 / number2
        print("The result is:", result)
    else :
        print("Error: Division by zero is not allowed.")
else:
    print(" Invalid operation. please enter one of +, -, *, /.")