def sub(num1, num2):
    """
    -------------------------------------------------------
    Takes two numbers and subtracts them.
    -------------------------------------------------------
    Parameters:
        num1 - first number from user (int)
        num2 - second number from user (int)
    Returns:
        result - the value of num1 minus num2 (int)
    -------------------------------------------------------
    """
    result = num1 - num2
    return result


# Main Program
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

result = sub(num1, num2)
print("Result:", result)
