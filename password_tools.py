import random
import string


def generate_password(length=16, use_symbols=True):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation if use_symbols else ""

    all_chars = letters + digits + symbols

    if length < 8:
        raise ValueError("Password length should be at least 8")

    password = ''.join(random.choice(all_chars) for _ in range(length))
    return password


def check_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"
