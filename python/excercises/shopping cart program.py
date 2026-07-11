# Exercise 2: shopping cart program

item=input("What would you like to buy?: ")
price=float(input("What is the price?: "))
quantity=int(input(f"How many {item}(s) would you like to buy?: "))
total=price * quantity
print(f"You have bought {quantity} {item}(s)")
print(f"Your total is ${total}")