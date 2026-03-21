def load_common_passwords(filename):
    try:
        with open(filename, "r") as file:
            return set(line.strip() for line in file)
    except FileNotFoundError:
        return set()

def is_common_password(password, common_passwords):
    return password in common_passwords

def has_common_pattern(password, common_passwords):
    for common in common_passwords:
        if common in password:
            return True
    return False