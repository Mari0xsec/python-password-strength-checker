
import re

print("=== PASSWORD STRENGTH CHECKER ===")

password = input("Enter a password to test: ")

score = 0

if len(password) >= 12:
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"[0-9]", password):
    score += 1

if re.search(r"[^A-Za-z0-9]", password):
    score += 1

if score <= 2:
    print("Password strength: WEAK")
elif score <= 4:
    print("Password strength: MODERATE")
else:
    print("Password strength: STRONG")

print("Score:", score, "/ 5")
