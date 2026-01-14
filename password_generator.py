import random 
import string

#password generator function
def generate_password(length, complexity):

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits      
    special_characters = string.punctuation

    if complexity == 1:
        characters = lowercase
    elif complexity == 2:
        characters = lowercase + uppercase      
    elif complexity == 3:
        characters = lowercase + uppercase + digits
    elif complexity == 4:
        characters = lowercase + uppercase + digits + special_characters
    else:
        raise ValueError("Complexity must be between 1 and 4")      

    password = ''.join(random.choice(characters) for i in range(length))
    return password
#password sterngth checker function
def check_password_strength(password):

    strength_points = 0

    if len(password) >= 8:
        strength_points += 1
    if any(char.islower() for char in password):
        strength_points += 1
    if any(char.isupper() for char in password):
        strength_points += 1
    if any(char.isdigit() for char in password):
        strength_points += 1
    if any(char in string.punctuation for char in password):
        strength_points += 1

    if strength_points <= 2:
        return "Very Weak"
    elif strength_points == 3:
        return "Weak"
    elif strength_points == 4:
        return "Medium"
    elif strength_points == 5:
        return "Strong"
    else:
        return "Very Strong"

#main program
print("-----Welcome to the Password Generator!-----")

length = int(input("Enter the password length: "))

print("\nSelect complexity level:")
print("1 - Lowercase letters only")
print("2 - Lowercase and Uppercase letters")
print("3 - Lowercase, Uppercase letters and Digits")
print("4 - Lowercase, Uppercase letters, Digits and Special Characters")

complexity = int(input("Enter the complexity level (1-4): "))  

password = generate_password(length, complexity)

if password:
    strength = check_password_strength(password)
    print(f"\nGenerated Password: {password}")
    print(f"Password Strength: {strength}")
else:
    print("invalid complexity level.")
