number = 1

while number < 10:
    print(number)

    if number % 2 == 0:
        print("Even")
        number = number + 2
    else:
        print("Odd")

print("Done")