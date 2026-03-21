import math
import string

def get_charset_size(password):
    size = 0
    if any(c.islower() for c in password):
        size += 26
    if any(c.isupper() for c in password):
        size += 26
    if any(c.isdigit() for c in password):
        size += 10
    if any(c in string.punctuation for c in password):
        size += len(string.punctuation)
    return size

def calculate_entropy(password):
    charset_size = get_charset_size(password)
    if charset_size == 0:
        return 0
    return math.log2(charset_size ** len(password))

def classify_strength(entropy):
    if entropy < 35:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    else:
        return "Strong"