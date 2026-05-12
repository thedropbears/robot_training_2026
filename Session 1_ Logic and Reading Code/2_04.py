money = 12
price = 10

if money >= price:
    print("Attempting purchase")

    change = money - price

    if change < 0:
        print("Error in change calculation")
    else:
        print("Purchase successful")
        print("Change:", change)

else:
    print("Not enough money")

print("Transaction complete")