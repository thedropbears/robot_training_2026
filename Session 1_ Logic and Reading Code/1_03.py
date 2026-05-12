money = 20
price = 15
discount = True

if discount:
    price = price - 5
    print("Discount applied")

if money >= price:
    print("Can afford")
    money = money - price

    if money < 10:
        print("Low remaining money")
    else:
        print("Still have money")
else:
    print("Cannot buy")

print(money)