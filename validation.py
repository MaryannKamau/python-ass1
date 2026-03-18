import re
import getpass

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(pattern, email):
        return "Valid"
    return "Invalid"

def validate_password(password):

    if len(password) >= 8 and any(c.isalpha() for c in password) and any(c.isdigit() for c in password):
        return "Valid"
    return "Invalid"
  

def validate_phone_number(phone_number):
    pattern = r'^(07|01)\d{8}$'
    if re.match(pattern, phone_number):
        return "Valid"
    return "Invalid"


email = input("Enter your Email: ")

password = getpass.getpass("Enter your Password: ")

phone_number = input("Enter your Phone Number: ")


print(f"Email: {validate_email(email)}")
print(f"Phone: {validate_phone_number(phone_number)}")
print(f"Password: {validate_password(password)}")