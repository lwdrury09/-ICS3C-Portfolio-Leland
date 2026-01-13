# ---------------------------------------------------------
# Academic Integrity Declaration
# I, ___Leland_____________, confirm that this work is my
# own. I have not used AI tools or received external help.
# ---------------------------------------------------------
# =========================================================
# TASK 1: Vending Machine Program
# ---------------------------------------------------------
# Requirements:
# - Simulate a vending machine with 3 items:
#     1. Chips – $2.00
#     2. Chocolate – $2.50
#     3. Soda – $3.00
# - Ask user to choose an item (1–3)
# - Ask user to insert money
# - If money < cost → print "Not enough money. Transaction cancelled."
# - If money == cost → print "Enjoy your item!"
# - If money > cost → print "Enjoy your item! Your change is $X."
#
# Pseudocode:
#1. Show the user a menu of 3 items:
#       1. Chips – $2.00
#       2. Chocolate – $2.50
#       3. Soda – $3.00
# 2. Ask the user to choose an item by entering a number (1–3).
# 3. Set the price of the item based on their choice.
# 4. Ask the user to insert money.
# 5. If the money is less than the item cost:
#       Show “Not enough money. Transaction cancelled.”
# 6. If the money is equal to the item cost:
#       Show “Enjoy your item!”
# 7. If the money is more than the item cost:
#       Calculate the change = money - cost
#       Show “Enjoy your item! Your change is (The ammount of change).”
# 8. End the program.

----------------------------------------------------------------

# Flowchart:
# Start
# v
# Display the vending machine menu with 3 items
# Start
# v
# Display the vending machine menu with 3 items
# v
# Ask the user to pick an item (1, 2, or 3)
# v
# Set the cost of the selected item
# v
# Ask the user to insert money
# v
# Is the money less than the cost?
#  - Yes → Print “Not enough money. Transaction cancelled.” → End
#  - No → Is the money equal to the cost?
#         - Yes → Print “Enjoy your item!” → End
#         - No → Calculate change (money - cost)
#                  Print “Enjoy your item! Your change is $X.” → End

# Python Code:
# =========================================================
# (Write your Python code here)
items = ["Water", "Juice", "Soda"]
prices = [1.00, 1.50, 2.00]

print("Welcome to the vending machine!")

while True:
    print("\nMenu:")
    print("1. Water - $1.00")
    print("2. Juice - $1.50")
    print("3. Soda  - $2.00")
    print("4. Cancel")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thanks for visiting!")
        break

    if choice in ["1", "2", "3"]:
        index = int(choice) - 1
        print(f"You chose {items[index]} which costs ${prices[index]:.2f}")

        money = float(input("Insert money: "))

        if money >= prices[index]:
            change = money - prices[index]
            print(f"Here is your {items[index]}!")
            if change > 0:
                print(f"Your change is ${change:.2f}")
        else:
            print("Not enough money. Try again.")
    else:
        print("Invalid choice. Please enter 1-4.")




# =========================================================
# TASK 2: Movie Ticket Price Calculator
# ---------------------------------------------------------
# Requirements:
# - Ask user for age
# - Ask if user is a student (Yes/No)
# - Ticket prices:
#     Under 12 → $8
#     12–17 → $10
#     18–64 → $12
#     65+ → $6
# - If student AND over 12 → $2 discount
# - Output final ticket price
#
# Pseudocode:
# 1. Ask the user for their age.
# 2. Ask the user if they are a student (Yes/No).
# 3. Set the base ticket price using these rules:
#       - Under 12 → $8
#       - 12 to 17 → $10
#       - 18 to 64 → $12
#       - 65 and older → $6
# 4. If the person is a student AND older than 12,
#       apply a $2 discount to the ticket price.
# 5. Show the final ticket price to the user.
# 6. End the program.
#
# Flowchart:
# Start
# v
# Ask for user's age
# v
# Ask if user is a student (Yes or No)
# v
# Decide ticket price based on age:
#   Under 12 → $8
#   12–17 → $10
#   18–64 → $12
#   65+ → $6
# v
# Is the user a student AND over 12?
# - Yes → Subtract $2 discount
# - No → Keep same price
# v
# Show final ticket price
# v
# End
#
# Python Code:
# =========================================================
# (Write your Python code here)
# Ticket Price Program

# Ask for the user's age
age = int(input("Enter your age: "))

# Ask if the user is a student
student = input("Are you a student? (yes or no): ")

# Figure out the base ticket price
if age < 12:
    ticket_price = 8
elif age <= 17:
    ticket_price = 10
elif age <= 64:
    ticket_price = 12
else:
    ticket_price = 6

# Give a $2 discount if the user is a student and older than 12
if student == "yes" and age > 12:
    ticket_price = ticket_price - 2
    print("You got a student discount!")

# Show the final ticket price
print("Your ticket price is: $", ticket_price)

