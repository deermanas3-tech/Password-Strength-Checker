
import os
import base64
import hashlib
import getpass

def make_key(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000,
        dklen=32
    )

def protect_file():
    filename = input("Enter file name: ")
    password = getpass.getpass("Enter password: ")

    try:
        with open(filename, "rb") as file:
            data = file.read()

        salt = os.urandom(16)
        key = make_key(password, salt)

        # Educational demonstration only:
        # This is NOT secure encryption.
        encrypted = bytes(
            value ^ key[index % len(key)]
            for index, value in enumerate(data)
        )

        output = filename + ".protected"

        with open(output, "wb") as file:
            file.write(salt + encrypted)

        print("Protected file created:", output)
        print("Note: This demo is not secure encryption.")

    except FileNotFoundError:
        print("File not found.")

def restore_file():
    filename = input("Enter protected file name: ")
    password = getpass.getpass("Enter password: ")

    try:
        with open(filename, "rb") as file:
            content = file.read()

        salt = content[:16]
        encrypted = content[16:]
        key = make_key(password, salt)

        restored = bytes(
            value ^ key[index % len(key)]
            for index, value in enumerate(encrypted)
        )

        output = filename.replace(".protected", ".restored")

        with open(output, "wb") as file:
            file.write(restored)

        print("Restored file created:", output)

    except FileNotFoundError:
        print("File not found.")

print("===== FILE PROTECTION UTILITY =====")
print("1. Protect File")
print("2. Restore File")

choice = input("Enter choice: ")

if choice == "1":
    protect_file()
elif choice == "2":
    restore_file()
else:
    print("Invalid choice")
