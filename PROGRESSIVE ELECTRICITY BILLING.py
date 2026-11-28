units = int(input("Enter electricity units consumed: "))

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = 200 + (units - 100) * 3
elif units <= 300:
    bill = 500 + (units - 200) * 5
else:
    bill = 1000 + (units - 300) * 7

bill = bill + 50

print("Electricity Bill =", bill)