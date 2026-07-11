## typecasting is the process of converting a variable from one data type to another

name= "kr"
age=15
gpa=3.9
is_student=True

#printing the data type

print(type(name)) #output= <class 'str'>
print(type(age)) #output= <class 'int'>
print(type(gpa)) #output= <class 'float'>
print(type(is_student)) #output= <class 'bool'>

# converting a variable from one data type to another

# converting the gpa to an integer

gpa=int(gpa)
print(gpa) ##output= 3

# converting the age to a float
age=float(age)
print(age) # output: 15.0

# converting age to a string

age=str(age)
print(age) # output=25
print(type(age)) # prove that the output is a string

age=15 # write the variable again and select  and run ONLY this block to see the result
age= str(age)
age +="1" # this adds the string right after the actual variable of age in this case 15
print(age) # output: 151

name = bool(name) # changing the str to boolean
print(name)
