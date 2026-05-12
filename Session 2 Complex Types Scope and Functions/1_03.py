money = 25
price = 20
member = True
discount = 5

if member:
    price = price - discount

if money >= price:
    print("Purchase approved")
    money = money - price

    if money < 5:
        print("Low balance warning")
    else:
        print("Enough balance left")

else:
    print("Not enough money")

if money < 0:
    print("Balance error")

print("Final balance:", money)