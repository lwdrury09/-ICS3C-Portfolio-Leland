numbers = [1, 2, 3, 4]

# Open a file in .txt named hello.txt
with open("numbers.txt", "w") as file:
    for num in numbers:
        file.write(str(num) + "\n")