# Ask the user the first number.
first_number = (int(input("Choose one number ")))
# Ask the user the second number.
second_number = (int(input("Choose another number")))
# Ask the user which operation they want to perform.
# The user may choose addition (+), subtraction (-), modulus (%), or multiplication (*).
choose = (str(input("Choose +, -, %, *")))


# If the user chooses addition, add both numbers and print the result.
if choose == '+':
    print(first_number + second_number)

# If the user chooses subtraction, subtract the second number from the first.
elif choose == '-':
    print(first_number - second_number)

# If the user chooses modulus, calculate the remainder of the division.
elif choose == '%':
    print(first_number / second_number)

# If the user chooses multiplication, multiply both numbers.
elif choose == '*':
    print(first_number * second_number)

# If the input is none of the valid operations, show an error message.
else:
    print("Invalid input")



