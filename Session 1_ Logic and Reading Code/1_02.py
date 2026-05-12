score = 45
bonus = 10

if score < 50:
    print("Initial fail")
    score = score + bonus

if score >= 50:
    print("Now passing")

if score > 70:
    print("Good result")
else:
    print("Average result")

print(score)