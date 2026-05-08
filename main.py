print("Simple Calculator")

num1 = float(input("Enter first number: "))
operator = input("Enter third number (+, -, *, /): ")
num2 = float(input("Enter second number: "))

#i have fixed the bug
if operator == "+":
	result = num1 + num2
	print("Result:", result)
elif operator == "-":
	result = num1 - num2
	print("Result:", result)
elif operator == "*":
	result = num1 * num2
	print("Result:", result)
elif operator == "/":
	if num2 != 0:
		result = num1 / num2
		print("Result:", result)
	elif num2 == 0:
		print("Error: Division by zero is not allowed.")
else:
	print("Invalid operator.")
