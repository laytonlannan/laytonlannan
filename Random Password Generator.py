import string
import random
# Ask user how long the password should be.
ask_user = int(input("How many characters do you want in your password? "))

# Character pools
letters = string.ascii_letters # a-z and A-Z
numbers = string.digits # 0-9
symbols = string.punctuation # ! @ # $ % etc.

# Combine everything
all_characters = letters + numbers + symbols

# Generate the password.
password = ""
for i in range(ask_user):
    password += random.choice(all_characters)

# Print the result.
print("Your password is:", password)
