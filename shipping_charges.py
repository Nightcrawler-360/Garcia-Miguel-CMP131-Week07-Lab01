
# Student Name: Miguel Garcia
# Course Number: CMP 131
# Week Number: 7
# Lab Number: 1
# Assignment Title: Fast Freight Shipping Charges


print("Fast Freight Shipping Charges")


weight = float(input("Enter package weight in kg: "))


while weight <= 0 or weight > 20:
    print("Invalid weight.")
    weight = float(input("Enter package weight again: "))

distance = int(input("Enter shipping distance in miles: "))

while distance < 10 or distance > 3000:
    print("Invalid distance.")
    distance = int(input("Enter shipping distance again: "))


if weight <= 2:
    rate = 1.10
elif weight <= 6:
    rate = 2.20
elif weight <= 10:
    rate = 3.70
else:
    rate = 4.80


shipping_charge = rate * (distance / 500)


print()
print("Shipping Summary")
print(f"Package Weight: {weight} kg")
print(f"Shipping Distance: {distance} miles")
print(f"Rate per 500 Miles: ${rate:.2f}")
print(f"Total Shipping Charge: ${shipping_charge:.2f}")
