# =========================================
# Personal Information Manager
# Author: Your Name
# Description: Week 1 Python Basics Project
# =========================================

# -------- Step 6: Welcome Message --------
print("=" * 40)
print("   PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()

# -------- Step 2: Store Static Information --------
name = "Priya"      # stores name as string
age = 20                # stores age as integer
city = "Rajamundry"      # stores city name
hobby = "listening music"    # stores hobby

# -------- Step 3: Get User Input --------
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

# -------- Step 6: Enhancement (Age in Months) --------
age_in_months = age * 12

# -------- Step 4: Display Information --------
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

# -------- Step 6: Goodbye Message --------
print()
print("=" * 40)
print("Thank you for using the program!")
print("=" * 40)
