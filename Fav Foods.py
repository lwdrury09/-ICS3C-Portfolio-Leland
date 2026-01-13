# Step 1: Create a list called 'foods' that stores 5 of your favourite foods.
foods = ["pizza", "pasta", "tacos", "ice cream", "poutine"]

# Step 2: Print the entire list.
print(foods)

# Step 3: Print the FIRST and LAST food using their index numbers.
print(foods[0])
print(foods[-1])

# Step 4: Use len() to find how many foods are in your list.
print(len(foods))

# Step 5: Use a for loop to print each food on its own line.
for food in foods:
    print(food)

# Bonus Challenge:
# - Add one more food to your list using append()
# - Print your list again to see the change.
foods.append("burgers")
print(foods)
