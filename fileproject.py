import random as ra
import string as str
def generate_password(length):
    if length < 6:
        print("Password should be at least 6 characters")
        return 

    letters = str.ascii_letters   
    digits = str.digits          
    symbols = str.punctuation   

    password = [
        ra.choice(letters),
        ra.choice(digits),
        ra.choice(symbols)
                                ]
    all_char = letters + digits + symbols
    for i in range(length - 3):
        password.append(ra.choice(all_char))
    ra.shuffle(password)
    return ''.join(password)

def check_strength(password):
    length = len(password)
    lower = any(k.islower() for k in password)
    upper = any(k.isupper() for k in password)
    digits = any(k.isdigits() for k in password)
    symbol = any(k in str.punctuation for k in password)

    if length >= 12 and lower and upper and digits and symbol:
        return "Strong password"
    elif length >= 8 and lower and upper and (digits or symbol):
        return "Medium password"
    else:
        return "Weak password"
print("💫 Welcome to the Password Generator 💫")

while True:
    try:
        length = int(input("Enter desired password length: "))
        password = generate_password(length)
        if password:
            print("Generated Password:", password)
            print("Password Strength:", check_strength(password))
        print()
    except ValueError:
        print(" Please enter a valid number length")
        continue


    choice = input("Generate another password: ").lower()
    if choice != 'yes':
        print("Try agin💖")
        break
