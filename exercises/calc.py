#basic simple calculator
operator= (input("enter the operator:"))
num1= int(input("enter 1st num"))
num2= int (input("enter 2nd num"))
if operator=="+":
    print(num1+num2)
elif operator=="-":
    print(num1-num2)
elif operator=="*":
    print(num1*num2)
elif operator=="/":
    print(round(num1/num2, 3))
else:
    print ("we cant run")


