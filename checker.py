"""Rate password strength. Runs offline and stores nothing."""
import getpass
import math
import re

COMMON = {"password", "123456", "12345678", "qwerty", "admin", "admin123", "welcome", "password123", "password@123"}
SETS = [(r"[a-z]", 26), (r"[A-Z]", 26), (r"\d", 10), (r"[^a-zA-Z0-9]", 32)]


def check(password):
    if password.lower() in COMMON:
        return "Very weak", 0.0, ["This is a very common password"]
    pool = sum(size for pattern, size in SETS if re.search(pattern, password))
    bits = len(password) * math.log2(pool) if pool else 0.0
    tips = []
    if len(password) < 12:
        tips.append("Use at least 12 characters")
    if re.search(r"(.)\1\1", password):
        tips.append("Avoid repeating the same character")
        bits *= 0.7
    rating = "Weak" if bits < 50 or len(password) < 8 else "Medium" if bits < 75 else "Strong"
    return rating, bits, tips


def main():
    rating, bits, tips = check(getpass.getpass("Password (hidden): "))
    print(f"Strength: {rating} (about {bits:.0f} bits, a rough estimate)")
    for tip in tips:
        print(f"- {tip}")


if __name__ == "__main__":
    main()
