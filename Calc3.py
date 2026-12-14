num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b
def pow(a, b):
    return a ** b

print("\nSelect an operation:")
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")
print("5 - Exponentiation")

calculation = int(input("Enter your choice: "))

if calculation ==1:
    print(add(num1, num2))
elif calculation == 2:
    print (sub(num1, num2))
elif calculation ==3 :
    print (mul(num1, num2))  
elif calculation == 4:
    print (div(num1, num2))
elif calculation == 5:
    print (pow(num1, num2))
else:
    print("Invalid selection. Choose 1, 2, 3, or 4.") 