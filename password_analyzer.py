print("================================")
print("      PASSWORD ANALYZER")
print("================================")

password = input("Enter your password: ")
print("Analyzing your password...")
score = 100
def password_length(password):
    if len(password) < 8:
        return False
    return True

def has_extra_sec(password):
    if len(password) >= 12:
        return True
    return False

def has_uppercase(password):
    for char in password:
        if char.isupper():
            return True
    return False
            

def has_lowercase(password):
    for char in password:
        if char.islower():
            return True
    return False

def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
    return False
            


def has_special_character(password):
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    for char in password:
        if char in special_characters:
            return True
    return False
        

def has_repeated_characters(password):
    for i in range(len(password) - 2):
        if password[i] == password[i + 1] == password[i + 2]:
            return True
    return False

def has_common_patterns(password):
    common_passwords = ["password", "123456", "123456789", "qwerty", "abc123", "password1", "111111", "12345678", "iloveyou", "admin"]
    for pattern in common_passwords:
        if pattern in password.lower():
            return True
    return False




length = password_length(password)
uppercase = has_uppercase(password)
lowercase = has_lowercase(password)
digit = has_digit(password)
special_character = has_special_character(password)
extra_sec = has_extra_sec(password)
repeated_characters = has_repeated_characters(password)
common_patterns = has_common_patterns(password)
if not length:
    score -= 20
if not uppercase:
    score -= 10
if not lowercase:
    score -= 10
if not digit:
    score -= 10
if not special_character:
    score -= 10
if not extra_sec:
    score -= 5
if repeated_characters:
    score -= 10 
if common_patterns:
    score -= 10

if score < 0:
    score = 0

if score >= 90:
    strength = "Very Strong"
elif score >= 70:
    strength = "Strong"
elif score >= 50:
    strength = "Moderate"
else:
    strength = "Weak"



print("================================")
print("      RESULTS")
print("================================")

print(f"Password given: ---------------- {len(password)*'*'}")
print("================================")
print(f"Password length: ---------------- {len(password)}")
print(f"Score breakdown: {score}/100")
print(f"Contains uppercase letters: ------ {uppercase}")
print(f"Contains lowercase letters: ------ {lowercase}")    
print(f"Contains digits: ----------------- {digit}")
print(f"Contains special characters: ----- {special_character}")
print(f"Contains extra security: --------- {extra_sec}")
print(f"Contains repeated characters: ---- {repeated_characters}")
print(f"Password strength: -------------- {strength}")



print("================================")
print("      SUGGESTIONS")
print("================================")

suggestions = []



if not length:
    suggestions.append("Your password should be at least 8 characters long.")

if length and not extra_sec:
    suggestions.append("Consider making your password at least 12 characters long.")

if not uppercase:
    suggestions.append("Consider adding uppercase letters.")

if not lowercase:
    suggestions.append("Consider adding lowercase letters.")

if not digit:
    suggestions.append("Consider adding digits.")

if not special_character:
    suggestions.append("Consider adding special characters.")

if repeated_characters:
    suggestions.append("Avoid using three or more identical consecutive characters.")

if common_patterns:
    suggestions.append("Your password contains common patterns. Consider using a more unique password.")

if len(suggestions) == 0:
    print("Cool! Your password passed all configured checks.")
else:
    for suggestion in suggestions:
        print("- " + suggestion)
