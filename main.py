import math
import string

# Load common passwords
def load_common_passwords(filename):
    try:
        with open(filename, "r") as file:
            return set(line.strip() for line in file)
    except FileNotFoundError:
        return set()

# Check character types
def check_character_types(password):
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    return has_upper, has_lower, has_digit, has_symbol

# Calculate character set size
def get_charset_size(has_upper, has_lower, has_digit, has_symbol):
    size = 0
    if has_lower:
        size += 26
    if has_upper:
        size += 26
    if has_digit:
        size += 10
    if has_symbol:
        size += len(string.punctuation)
    return size

# Calculate entropy
def calculate_entropy(password, charset_size):
    if charset_size == 0:
        return 0
    return math.log2(charset_size ** len(password))

# Classify strength
def classify_strength(entropy):
    if entropy < 35:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    else:
        return "Strong"


# Generate suggestions
def generate_suggestions(password, has_upper, has_lower, has_digit, has_symbol):
    suggestions = []

    if len(password) < 12:
        suggestions.append("Increase password length to at least 12 characters")

    if not has_upper:
        suggestions.append("Add uppercase letters")

    if not has_lower:
        suggestions.append("Add lowercase letters")

    if not has_digit:
        suggestions.append("Include numbers")

    if not has_symbol:
        suggestions.append("Add special characters like @#$%")

    return suggestions

# Main program
def main():

    print("\n--- Password Strength Analyzer ---\n")

    password = input("Enter password: ")

    common_passwords = load_common_passwords("common_passwords.txt")

    has_upper, has_lower, has_digit, has_symbol = check_character_types(password)

    charset_size = get_charset_size(has_upper, has_lower, has_digit, has_symbol)

    entropy = calculate_entropy(password, charset_size)

    strength = classify_strength(entropy)

    suggestions = generate_suggestions(password, has_upper, has_lower, has_digit, has_symbol)

    print("\n--- Password Analysis Report ---")

    print("Password Length:", len(password))
    print("Entropy: {:.2f} bits".format(entropy))
    print("Strength:", strength)

    if password in common_passwords:
        print("\n⚠ Warning: This is a commonly used password!")

    print("\nSuggestions:")
    if suggestions:
        for s in suggestions:
            print("-", s)
    else:
        print("Your password is strong!")

    print("\n--------------------------------")
    

if __name__ == "__main__":
    main()