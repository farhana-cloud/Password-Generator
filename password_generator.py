import random
import string

def generate_password(length, use_uppercase, use_lowercase, use_digits, use_punctuation):
    # Build the character set based on user choices
    characters = ""
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_punctuation:
        characters += string.punctuation
    
    if not characters:
        print("At least one character type must be selected.")
        return None
    
    # Generate a random password of the specified length
    password = ''.join(random.choices(characters, k=length))
    return password

def main():
    try:
        # Prompt the user for the desired password length
        length = int(input("Enter the desired password length: "))
        if length <= 0:
            print("Password length must be a positive integer.")
            return
        
        # Prompt for complexity options
        use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
        use_lowercase = input("Include lowercase letters? (y/n): ").lower() == 'y'
        use_digits = input("Include digits? (y/n): ").lower() == 'y'
        use_punctuation = input("Include punctuation/symbols? (y/n): ").lower() == 'y'
        
        # Generate the password
        password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_punctuation)
        if password:
            # Display the generated password
            print(f"Generated password: {password}")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the password length.")

if __name__ == "__main__":
    main()
