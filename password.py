# Program to check password strength

def check_password(password):

    length = len(password)

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_chars = "!@#$%^&*"

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True

    if length >= 8 and has_upper and has_lower and has_digit and has_special:
        print("Strong Password")
    elif length >= 6:
        print("Medium Password")
    else:
        print("Weak Password")


pwd = input("Enter your password: ")
check_password(pwd)