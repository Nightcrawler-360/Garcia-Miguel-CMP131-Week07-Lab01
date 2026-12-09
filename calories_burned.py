
# Student Name: Miguel Garcia
# Course Number: CMP 131
# Week Number: 7
# Lab Number: 1
# Assignment Title: Calories Burned

print("Calories Burned")


calories_per_minute = 3.6


for minutes in range(5, 31, 5):
    calories_burned = minutes * calories_per_minute
    print(f"{minutes} minutes: {calories_burned:.1f} calories")
