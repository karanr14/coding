## AUGMENTED OPERATORS

amount=1
#amount = amount+1 is what we would normally write to increase the variable by 1
#this can be written as:
amount+=1
print(amount) #ouput=2
#the same can be done for other operators, just the arithmetic operator before the equals to sign changes

## EXPONENTS

number = 4
number = number ** 2   # squaring
print(number) #output = 16
# to make an exponent augmented operator, put "**" before equal to sign

## MODULUS operator (remainder) symbol : %
digit=9
remainder = digit % 4
print(remainder) #output: 1

## ROUNDING A VARIABLE (round)
a=3.14
result=round(a)
print(result) #output = 3

## ABSOLUTE VALUE (abs) - distance of the number from zero

b = -4
absolute_value=abs(b)
print(absolute_value) # ouput : 4

## POWER OPERATOR (pow) - (x,y) x to the power y
power=pow(4,3)
print(power) # output: 64

## MAXIMUM (max) - finds the maximum value out of x,y,z: max(x,y,z)
x=3
y=10
z=13
max_value=max(x,y,z)
print(max_value) #output=13

## MINIMUM (min) - finds the minimum value out of x,y,z: max(x,y,z)
a=3
b=10
c=13
min_value=min(a,b,c)
print(min_value) #output=3

