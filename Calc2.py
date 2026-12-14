num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
add = (num1 +num2)
sub = (num1-num2)
mul = (num1*num2)
div = (num1/num2)

print("\nSelect an operation:")
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

calculation = float(input("Enter your choice: "))

if calculation ==1:
    print(add)
elif calculation == 2:
    print (sub)
elif calculation ==3 :
    print (mul)  
elif calculation == 4:
    print (div) 