
import hashlib
import secrets
import hmac
import time
from datetime import datetime

USERNAME = "admin"
MAX_ATTEMPTS = 3
LOCK_TIME = 300

salt = secrets.token_bytes(16)
stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    b"admin123",
    salt,
    600000
)

failed_attempts = 0
lock_until = 0

def log_attempt(username, status):
    with open("login_log.txt", "a") as file:
        file.write(
            f"{datetime.now()} | {username} | {status}\n"
        )

def login():
    global failed_attempts, lock_until

    username = input("Enter username: ")
    password = input("Enter password: ")

    if time.time() < lock_until:
        print("Login temporarily locked. Try again later.")
        log_attempt(username, "BLOCKED")
        return

    entered_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    valid_username = hmac.compare_digest(
        username.encode(), USERNAME.encode()
    )

    valid_password = hmac.compare_digest(
        entered_hash, stored_hash
    )

    if valid_username and valid_password:
        print("Login Successful!")
        failed_attempts = 0
        log_attempt(username, "SUCCESS")
    else:
        failed_attempts += 1
        print("Invalid username or password.")
        log_attempt(username, "FAILED")

        if failed_attempts >= MAX_ATTEMPTS:
            lock_until = time.time() + LOCK_TIME
            print("Account locked for 5 minutes.")

print("===== LOGIN ATTEMPT CONTROL SYSTEM =====")

while True:
    login()

    if time.time() < lock_until:
        break

    again = input("Continue? (yes/no): ").lower()
    if again != "yes":
        break
