print("Simple Calculator")

print("Enter first number : ")
Num1 = int(input())

print("Enter second number : ")
Num2 = int(input())

print("selection operator (+ , - , * , /) : ")
operator = input()

if(operator == "+"):
    print("Addition is : ", Num1 + Num2)
elif(operator == "-"):
    print("Substraction is : ", Num1 - Num2)
elif(operator == "*"):
    print("Multiplication is : ", Num1 * Num2)
elif(operator == "/"):
    if(Num2 != 0):
        print("Division is : ", Num1 / Num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")
