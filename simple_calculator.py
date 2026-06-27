num1 = int(input("Input number 1: "))
num2 = int(input("Input number 2: "))
Operator = input("Input your operator(+*/-): ")
if Operator == "+":
    Sum = num1 + num2
    print(Sum)
elif Operator == "-":
    Sum = num1 - num2
    print(Sum)
elif Operator == "/":
    Sum = num1 / num2
    print(Sum)
elif Operator == "*":
    Sum = num1 * num2
    print(Sum)
else:
    print("Please us the operators given below")