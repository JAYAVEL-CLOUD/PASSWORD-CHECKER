
import re

# Common weak passwords
COMMON_PASSWORDS = [
    "password",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "password123",
    "welcome123"
]


def check_password(password):

    score = 0
    suggestions = []

    print("\n" + "=" * 45)
    print("       PASSWORD SECURITY ANALYZER")
    print("=" * 45)

    # 1. Check password length
    if len(password) >= 12:
        score += 2
        print("[+] Password length: Excellent")
    elif len(password) >= 8:
        score += 1
        suggestions.append("Use at least 12 characters.")
        print("[+] Password length: Good")
    else:
        suggestions.append("Increase password length to 8-12 characters.")
        print("[-] Password length: Too short")

    # 2. Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
        print("[+] Uppercase letters: Found")
    else:
        suggestions.append("Add uppercase letters (A-Z).")
        print("[-] Uppercase letters: Missing")

    # 3. Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
        print("[+] Lowercase letters: Found")
    else:
        suggestions.append("Add lowercase letters (a-z).")
        print("[-] Lowercase letters: Missing")

    # 4. Check numbers
    if re.search(r"[0-9]", password):
        score += 1
        print("[+] Numbers: Found")
    else:
        suggestions.append("Add numbers (0-9).")
        print("[-] Numbers: Missing")

    # 5. Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
        print("[+] Special characters: Found")
    else:
        suggestions.append("Add special characters like @, #, or !.")
        print("[-] Special characters: Missing")

    # 6. Check common passwords
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.append("Avoid commonly used passwords.")
        print("[-] Common password detected!")
    else:
        print("[+] Common password check: Passed")

    # 7. Detect repeated characters
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        suggestions.append("Avoid repeating the same character.")
        print("[-] Repeated characters detected")
    else:
        print("[+] Repeated character check: Passed")

    # 8. Detect sequential patterns
    if any(pattern in password.lower() for pattern in
           ["123", "234", "345", "abc", "qwerty"]):
        score -= 1
        suggestions.append("Avoid predictable sequences.")
        print("[-] Sequential pattern detected")
    else:
        print("[+] Sequential pattern check: Passed")

    # Final score
    score = max(0, min(score, 6))

    print("\n" + "-" * 45)
    print("           FINAL SECURITY REPORT")
    print("-" * 45)

    print("Security Score:", score, "/ 6")

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MODERATE"
    else:
        strength = "STRONG"

    print("Password Strength:", strength)

    # Suggestions
    print("\nSECURITY RECOMMENDATIONS")

    if suggestions:
        for number, suggestion in enumerate(suggestions, 1):
            print(f"{number}. {suggestion}")
    else:
        print("Excellent! No basic improvements suggested.")

    print("=" * 45)


# Main application
def main():

    print("\nWELCOME TO PASSWORD SECURITY ANALYZER")

    while True:

        print("\n1. Check Password")
        print("2. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            password = input("Enter your password: ")

            if not password:
                print("Error: Password cannot be empty.")
                continue

            check_password(password)

        elif choice == "2":

            print("\nThank you for using Password Analyzer!")
            print("Stay Safe. Stay Secure.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
