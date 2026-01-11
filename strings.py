password = input("Enter your password: ").strip()

banner = """
Password Security Checker
Your password will be analyzed.
"""
print(banner)

first_letter = password[0]

if "@" in password or "#" in password:
    strength = "Strong"
else:
    strength = "Weak"

print(f"Your password starts with: {first_letter}")
print(f"Password strength: {strength}")
