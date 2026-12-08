
import re
from urllib.parse import urlparse

def analyze_email(email):
    score = 0
    warnings = []

    suspicious_words = [
        "urgent", "immediately", "verify your account",
        "password", "bank details", "click here",
        "account suspended", "otp"
    ]

    email_lower = email.lower()

    # Check suspicious words
    for word in suspicious_words:
        if word in email_lower:
            score += 1
            warnings.append("Suspicious word detected: " + word)

    # Extract links
    links = re.findall(r'https?://\S+', email)

    if links:
        warnings.append("Email contains a link")
        score += 1

    # Check shortened links
    short_domains = ["bit.ly", "tinyurl.com", "t.co", "is.gd"]

    for link in links:
        domain = urlparse(link).netloc.lower()

        if domain in short_domains:
            score += 2
            warnings.append("Shortened URL detected")

    # Check requests for sensitive information
    sensitive_words = [
        "personal information", "credit card",
        "bank details", "password", "otp"
    ]

    for word in sensitive_words:
        if word in email_lower:
            score += 1
            warnings.append("Sensitive information requested")
            break

    # Display result
    print("\n===== EMAIL RISK ANALYZER =====")
    print("Risk Score:", score)

    if score >= 5:
        print("Result: HIGH RISK")
    elif score >= 2:
        print("Result: MEDIUM RISK")
    else:
        print("Result: LOW RISK")

    print("\nWarnings:")
    if warnings:
        for warning in warnings:
            print("-", warning)
    else:
        print("No suspicious signs found.")


print("===== Email Risk Analyzer =====")
email = input("Enter email message: ")
analyze_email(email)
