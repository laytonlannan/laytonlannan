first_number = (int(input("Choose one number ")))
second_number = (int(input("Choose another number")))
choose = (str(input("Choose +, -, %, *")))



if choose == '+':
    print(first_number + second_number)
elif choose == '-':
    print(first_number - second_number)
elif choose == '%':
    print(first_number % second_number)
elif choose == '*':
    print(first_number * second_number)
else:
    print("Invalid input")

