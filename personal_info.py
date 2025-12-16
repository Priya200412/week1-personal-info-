# =========================================
# Personal Information Manager
# Author: Your Name
# Description: Week 1 Python Basics Project
# =========================================
print("=" * 40)
print("   PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()
name = "Priya"      # stores name as string
age = 20                # stores age as integer
city = "Rajamundry"      # stores city name
hobby = "listening music"    # stores hobby
print("Please enter the following details:")
print("-" * 30)
favorite_food = input("Enter your favorite food: ").strip()
while favorite_food == "":
    print("Input cannot be empty!")
    favorite_food = input("Enter your favorite food: ").strip()

favorite_color = input("Enter your favorite color: ").strip()
while favorite_color == "":
    print("Input cannot be empty!")
    favorite_color = input("Enter your favorite color: ").strip()
age_in_months = age * 12
print()
print("=" * 40)
print("        YOUR INFORMATION")
print("=" * 40)
print()
print(f"Name           : {name}")
print(f"Age            : {age} years ({age_in_months} months)")
print(f"City           : {city}")
print(f"Hobby          : {hobby}")
print()
print(f"Favorite Food  : {favorite_food}")
print(f"Favorite Color : {favorite_color}")
print()
print("=" * 40)
print("Thank you for using the program!")
print("=" * 40)

