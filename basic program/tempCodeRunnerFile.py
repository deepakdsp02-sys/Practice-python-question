num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /,**): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result =", num1 + num2)

elif operator == "-":
    print("Result =", num1 - num2)

elif operator == "*":
    print("Result =", num1 * num2)

elif operator == "/":
    if num2 != 0:
        print("Result =", num1 / num2)
    else:
        print("Cannot divide by zero")

elif operator =="**":
    if num1 == 0 and num2 >1:
        print ("1")
    else:
        print(f"result ={,num1**num2}")

else:
    print("Invalid operator")