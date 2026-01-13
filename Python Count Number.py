# Ask the user for a number
target = int(input("Enter a number to count up to: "))

# Start at 1
current = 1

# Count by 2's using a while loop
while current <= target:
    print(current)
    current += 2
