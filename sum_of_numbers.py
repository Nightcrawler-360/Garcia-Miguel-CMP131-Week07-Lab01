
# Student Name: Miguel Garcia
# Course Number: CMP 131
# Week Number: 7
# Lab Number: 1
# Assignment Title: Sum of Numbers
# Date: 12/08/2026

print("Sum of Numbers")

# Get user input
number = int(input("Enter a positive integer: "))

# Validate input
while number <= 0:
    print("Invalid number.")
    number = int(input("Enter a positive integer: "))

# Initialize accumulator
total = 0

# Calculate sum
for i in range(1, number + 1):
    total = total + i

# Display results
print(f"Number entered: {number}")
print(f"Sum of numbers: {total}")
