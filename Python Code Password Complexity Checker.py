import re

def password_complexity(password):
    score = 0

    # Conditions
    length = len(password) >= 8
    upper = bool(re.search(r"[A-Z]", password))
    lower = bool(re.search(r"[a-z]", password))
    digit = bool(re.search(r"[0-9]", password))
    special = bool(re.search(r"[!@#$%^&*()_+=\-{};:'\",.<>?/]", password))

    # Scoring
    score += length + upper + lower + digit + special

    # Strength levels
    if score == 5:
        strength = "Strong 💪"
    elif score >= 3:
        strength = "Medium ⚠️"
    else:
        strength = "Weak ❌"

    return strength, length, upper, lower, digit, special


def main():
    print("=== Password Complexity Checker ===")
    password = input("Enter your password: ")

    strength, length, upper, lower, digit, special = password_complexity(password)

    print("\nPassword Strength:", strength)

    print("\nDetails:")
    print("✔ Length >= 8:", length)
    print("✔ Uppercase present:", upper)
    print("✔ Lowercase present:", lower)
    print("✔ Number present:", digit)
    print("✔ Special character present:", special)

    print("\nSuggestions:")
    if not length:
        print("- Make password at least 8 characters long")
    if not upper:
        print("- Add uppercase letters (A-Z)")
    if not lower:
        print("- Add lowercase letters (a-z)")
    if not digit:
        print("- Include numbers (0-9)")
    if not special:
        print("- Use special characters (!@#$...)")

    if strength == "Strong 💪":
        print("- Your password is secure!")


if __name__ == "__main__":
    main()