# SSCM4910 lab project - a four-operation calculator
def add(a, b):
	return a + b

def subtract(a, b):
	return a - b

def multiply(a, b):
	return a * b

def divide(a, b):
	return a / b

def CircleArea(r):
	if r >= 0:
		return 3.14 * r * r
	else:
		return "Error"

def power(base, exponent):
	if exponent == 0:
		return 1
	else:
		return pow(base, exponent)

def main():
	while True:
		a = float(input("First number: "))
		op = input("Operator (+ - * / ^): ")
		b = float(input("Second number: "))
		if op == "+":
			print("Result: ", add(a, b))
		elif op == "-":
			print("Result: ", subtract(a, b))
		elif op == "*":
			print("Result: ", multiply(a, b))
		elif op == "/":
			print("Result: ", divide(a, b))
		elif op == "^":
			print("Result: ", power(a, b))
		else:
			print("Unknown operator: ", op)

if __name__ == "__main__":
	main()
