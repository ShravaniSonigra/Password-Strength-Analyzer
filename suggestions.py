import string

def generate_suggestions(password):
    suggestions = []

    if len(password) < 12:
        suggestions.append("Increase password length to at least 12 characters")

    if not any(c.isupper() for c in password):
        suggestions.append("Add uppercase letters")

    if not any(c.islower() for c in password):
        suggestions.append("Add lowercase letters")

    if not any(c.isdigit() for c in password):
        suggestions.append("Include numbers")

    if not any(c in string.punctuation for c in password):
        suggestions.append("Add special characters like @#$%")

    return suggestions