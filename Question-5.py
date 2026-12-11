mark = float(input())

prsnt = mark / 6

if(prsnt > 70):
    print(f"You have scored{prsnt : .2f}% of marks")
    print("First Class with Distinction")
elif(prsnt <= 70 and prsnt >= 60):
    print(f"You have scored{prsnt : .2f}% of marks")
    print("First Class")
elif(prsnt < 60 and prsnt > 50):
    print(f"You have scored{prsnt : .2f}% of marks")
    print("Second Class")
elif(prsnt <= 50 and prsnt >= 35):
    print(f"You have scored{prsnt : .2f}% of marks")
    print("Passed")
else:
    print(f"You have scored{prsnt : .2f}% of marks")
    print("Failed")