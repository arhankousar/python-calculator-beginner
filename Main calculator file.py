name_user= str(input("Enter Your Name: "))
operation= str(input("Enter Operation to be perfomed (+,-,*,/): "))
if operation not in ['+', '-', '*', '/']:
    print("Invalid operation. Please enter one of +, -, *, /.")
if operation == '+':
    num1 = float(input("Enter Your first Number:"))
    num2 = float(input("Enter Your second number"))
    sum = num1 + num2
    print("The desired output is: " , sum)
elif operation == '-':
    num1= float(input("Enter your first number:"))
    num2 = float(input("Enter your second number:"))
    other = num1 - num2
    print("The desired Output is: ", other)
elif operation =='*':
    num1 = float(input("Enter your first number:"))
    num2 = float(input("Enter your second number :"))
    prod = num1 * num2
    print("The Desired Outcome is: " , prod)
elif operation == '/':
    num1  = float(input("Enter Your Number:"))
    num2= float(input("Enter Your Second Number:"))
    if num2 == 0:
        print("Error: Division by zero is not allowed. ")
    else:
        div = num1/num2
        print("The Desired Outcome is: " , div)

print("Thank you for using the calculator," , name_user)

