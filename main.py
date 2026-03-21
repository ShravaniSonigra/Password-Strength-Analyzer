from entropy import calculate_entropy, classify_strength
from dictionary_check import load_common_passwords, is_common_password, has_common_pattern
from suggestions import generate_suggestions

def main():

    print("\n--- Password Strength Analyzer ---\n")

    password = input("Enter password: ")

    common_passwords = load_common_passwords("common_passwords.txt")

    entropy = calculate_entropy(password)
    strength = classify_strength(entropy)
    suggestions = generate_suggestions(password)

    print("\n--- Password Analysis Report ---")
    print("Length:", len(password))
    print("Entropy: {:.2f} bits".format(entropy))
    print("Strength:", strength)

    if is_common_password(password, common_passwords):
        print("\n⚠ This is a commonly used password!")

    elif has_common_pattern(password, common_passwords):
        print("\n⚠ Contains common password pattern!")

    print("\nSuggestions:")
    if suggestions:
        for s in suggestions:
            print("-", s)
    else:
        print("Strong password!")

    print("\n--------------------------------")

if __name__ == "__main__":
    main()