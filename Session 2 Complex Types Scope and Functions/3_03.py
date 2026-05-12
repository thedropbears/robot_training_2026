score = 50

def add_bonus():
    score = score + 10
    print("Inside function:", score)

add_bonus()

print("Outside function:", score)