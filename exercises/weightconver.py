#weight convertor
weight=float(input("enter your weight:"))
unit= input("kilogram or pounds(K or L)")
if unit == "K":
    weight= weight * 2.205
    units= "lbs."  #here we are converting kg to lbs
    print(f"your weight is: {round(weight,2)} {units}")
elif unit== "L":
    weight= weight/2.205
    units="kgs." #here we convert lbs to kgs
    print(f"your weight is: {round(weight,2)} {units} ")
else:
    print(f" {weight} is not valid")