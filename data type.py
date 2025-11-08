name="RAJIT"
age=11.5
weight=40
male=True

print("name value =",name,"data type =",type(name))
print("age value =",age,"data type =",type(age))
print("weight value =",weight,"data type =",type(weight))
print("male value =",male,"data type =",type(male))
print("\n\n\n\n after typecasting \n\n\n\n\n")
weight=float(weight)
age=int(age)
male=str(male)
name=bool(name)
print("name value =",name,"data type =",type(name))
print("age value =",age,"data type =",type(age))
print("weight value =",weight,"data type =",type(weight))
print("male value =",male,"data type =",type(male))