
import string
import secrets
import getpass

# COMMON PASSWORDS
common = [
    "password", "12345678", "qwerty123",
    "admin123", "welcome123", "password123",
    "iloveyou", "abc123", "123456789"
]

# SEQUENTIAL PATTERNS
patterns = [
    "12345", "23456", "34567", "45678",
    "56789", "abcdef", "qwerty", "98765"
]


# PASSWORD ANALYZER
def analyze(p):

    score = 0
    tips = []

    up = any(x.isupper() for x in p)
    low = any(x.islower() for x in p)
    num = any(x.isdigit() for x in p)
    sp = any(not x.isalnum() for x in p)

    # LENGTH CHECK
    if len(p) >= 12:
        score += 2
    elif len(p) >= 8:
        score += 1
    else:
        tips.append("Use at least 12 characters.")

    # CHARACTER CHECKS
    if up:
        score += 1
    else:
        tips.append("Add uppercase letters.")

    if low:
        score += 1
    else:
        tips.append("Add lowercase letters.")

    if num:
        score += 1
    else:
        tips.append("Add numbers.")

    if sp:
        score += 1
    else:
        tips.append("Add special characters.")

    # COMMON PASSWORD CHECK
    if p.lower() in common:
        score = 0
        tips.append("Avoid commonly used passwords.")

    # SEQUENCE CHECK
    if any(x in p.lower() for x in patterns):
        score -= 2
        tips.append("Avoid predictable sequences.")

    # REPEATED CHARACTER CHECK
    if len(p) >= 3:
        if any(p[i] == p[i+1] == p[i+2]
               for i in range(len(p)-2)):
            score -= 1
            tips.append("Avoid repeating the same character.")

    score = max(0, min(score, 6))

    # STRENGTH RESULT
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    print("\n========== ANALYSIS RESULT ==========")
    print("Password length:", len(p))
    print("Uppercase:", "Yes" if up else "No")
    print("Lowercase:", "Yes" if low else "No")
    print("Numbers:", "Yes" if num else "No")
    print("Special characters:", "Yes" if sp else "No")

    print("\nScore:", score, "/ 6")
    print("Password Strength:", strength)

    if tips:
        print("\nSuggestions:")
        for t in tips:
            print("-", t)
    else:
        print("\nNo basic improvements suggested.")


# PASSWORD GENERATOR
def generate():

    chars = string.ascii_letters + string.digits + "!@#$%^&*"

    while True:
        p = ''.join(secrets.choice(chars) for x in range(16))

        if (any(x.isupper() for x in p)
            and any(x.islower() for x in p)
            and any(x.isdigit() for x in p)
            and any(x in "!@#$%^&*" for x in p)):

            return p


# MAIN MENU
while True:

    print("\n====== PASSWORD STRENGTH ANALYZER ======")
    print("1. Analyze Password")
    print("2. Generate Strong Password")
    print("3. Exit")

    ch = input("\nEnter your choice: ")

    if ch == "1":

        p = getpass.getpass("Enter password: ")

        if not p:
            print("Password cannot be empty!")
        else:
            analyze(p)

    elif ch == "2":

        p = generate()

        print("\nGenerated Password:", p)
        print("Password Length:", len(p))

    elif ch == "3":

        print("\nThank you for using Password Strength Analyzer!")
        break

    else:
        print("Invalid choice! Try again.")