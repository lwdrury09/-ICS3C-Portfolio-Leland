"""
Assignment 4 - List
Name: Leland 
Date:
________________________________________________________________________________________________
PART A
________________________________________________________________________________________________
Prompt the user to enter positive numbers repeatedly which represent test scores. 
Continue accepting float inputs until the user enters -1.  
Value -1 will act as a sentinel to stop the input process. 
Store all positive numbers entered by the user in a list.  
After input ends, loop through the list and print each number on a new line. - This needs to be completed for a Level 4  
Bonus: Calculate the average of the test scores – One bonus mark
"""

# Create an empty list to store the scores
scores = []

# Ask the user for the first input
score = float(input("Enter test score (positive number, -1 to stop): "))

# Repeat until the value -1 is entered and then stop
while score != -1:

    # Only store positive numbers
    if score > 0:
        scores.append(score)
    else:
        print("Only positive numbers are allowed.")

    # Ask again
    score = float(input("Enter test score (positive number, -1 to stop): "))

# Display each score on a new line
print("Test scores entered:")
for value in scores:
    print(value)

# BONUS: average
if len(scores) > 0:
    total = 0
    i = 0
    while i < len(scores):
        total = total + scores[i]
        i = i + 1
    average = total / len(scores)
    print("The average is:", average)
else:
    print("No scores were entered.")






"""
________________________________________________________________________________________________
PART B
________________________________________________________________________________________________
Prompt the user to enter words repeatedly. 
Continue accepting input until the user enters "quit".  
The word "quit" will act as a stop for the input process. 
Store all words entered by the user in a list. 
After input ends, display all the words in the list. 
Ask the user if they want to check whether a specific word exists in the list: - This needs to be completed for a level 4 Level 4 
If yes, prompt them to enter a word. 
Display whether the word is found in the list.  
You may assume that the names are all lowercase including the word quit – You will lose marks for using upper(), lower() or find() 
"""

# Make an empty list to store the words
words = []

# Ask the user for the first word
word = input("Enter a word (type 'quit' to stop): ")

# Keep asking until the user types quit
while word != "quit":

    if word != "":
        words.append(word)
    else:
        print("You cannot enter an empty word.")

    word = input("Enter a word (type 'quit' to stop): ")

# Show all words entered
print("Words entered:")
for item in words:
    print(item)

# Ask the user if they want to check a word
check = input("Do you want to check if a word exists in the list? (yes/no): ")

if check == "yes":
    name = input("Enter the word to check: ")

    # Search for word
    if name in words:
        print(name, "is in the list!")
    else:
        print(name, "is NOT in the list.")


