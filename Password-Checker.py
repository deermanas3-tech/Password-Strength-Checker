
password = input("Enter your password: ")

length = len(password)

uppercase = any(ch.isupper() for ch in password)
lowercase = any(ch.islower() for ch in password)
number = any(ch.isdigit() for ch in password)
special = any(not ch.isalnum() for ch in password)

score = 0

if length >= 8:
    score += 1

if uppercase:
    score += 1

if lowercase:
    score += 1

if number:
    score += 1

if special:
    score += 1

print("\nPassword Analysis")

if score <= 2:
    print("Password Strength: Weak")

elif score <= 4:
    print("Password Strength: Medium")

else:
    print("Password Strength: Strong")

if length < 8:
    print("Use at least 8 characters")

if not uppercase:
    print("Add uppercase letters")

if not lowercase:
    print("Add lowercase letters")

if not number:
    print("Add numbers")

if not special:
    print("Add special characters")