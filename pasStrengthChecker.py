import re

password = input("Enter your password: ")

strength = 0

if re.search(r"\s", password):
    print("Invalid Password")

else: 
    # Check length
    if len(password) >= 8:
        strength += 1

    # Check uppercase
    if re.search("[A-Z]", password):
        strength += 1

    # Check lowercase
    if re.search("[a-z]", password):
        strength += 1

    # Check number
    if re.search("[0-9]", password):
        strength += 1

    if re.search("[@_#$&*]", password):
        strength += 1

    # Final Result
    if strength == 5:
        print("Very Strong Password")
    elif strength == 4:
        print("Strong Password")
    elif strength == 3:
        print("Medium Password")
    else:
        print("Weak Password")

