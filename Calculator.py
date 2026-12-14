#num1 = int(input( "Enter a whole number: "))
#num2 = int (input ("Enter the second whole number: "))
num1 = 50
num2 =15

print(num1)
print(num2)

add = (num1 +num2)
sub = (num1-num2)
mul = (num1*num2)
div = (num1/num2)
print("Addition : ", add)
print(" Substration :", sub)
print("Multiplication: ", mul)
print("Division : ", div)


calculation = int(input("Enter 1 for Addition, 2 for Substraction, 3 to multiply or 4 to divide:  ")) 

#calculation = 3 
if calculation == 1 :
    print (num1 + num2)
elif calculation == 2:
    print (num1 - num2)
elif calculation ==3 :
    print (num1 * num2)  
elif calculation == 4:
    print (num1 / num2) 



