import random
import string

def generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols):
    """Generate a random password based on user preferences"""
    
    # Build character pool based on user choices
    character_pool = ""
    
    if use_uppercase:
        character_pool += string.ascii_uppercase
    if use_lowercase:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation
    
    # Check if at least one option is selected
    if not character_pool:
        return None
    
    # Generate password
    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password

def get_user_preferences():
    """Get password preferences from user"""
    
    print("\n" + "="*50)
    print("PASSWORD GENERATOR")
    print("="*50)
    
    # Get password length
    while True:
        try:
            length = int(input("\nEnter password length (minimum 4): "))
            if length < 4:
                print("Password length must be at least 4 characters!")
                continue
            break
        except ValueError:
            print("Please enter a valid number!")
    
    # Get character type preferences
    print("\nSelect character types to include:")
    
    use_uppercase = input("Include uppercase letters (A-Z)? (y/n): ").lower() == 'y'
    use_lowercase = input("Include lowercase letters (a-z)? (y/n): ").lower() == 'y'
    use_digits = input("Include digits (0-9)? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols (!@#$%^&*)? (y/n): ").lower() == 'y'
    
    return length, use_uppercase, use_lowercase, use_digits, use_symbols

def calculate_password_strength(password):
    """Calculate and display password strength"""
    
    strength = 0
    feedback = []
    
    # Check length
    if len(password) >= 12:
        strength += 2
    elif len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password is too short (recommended: 12+ characters)")
    
    # Check character variety
    if any(c.isupper() for c in password):
        strength += 1
    else:
        feedback.append("Add uppercase letters for stronger password")
    
    if any(c.islower() for c in password):
        strength += 1
    else:
        feedback.append("Add lowercase letters for stronger password")
    
    if any(c.isdigit() for c in password):
        strength += 1
    else:
        feedback.append("Add numbers for stronger password")
    
    if any(c in string.punctuation for c in password):
        strength += 1
    else:
        feedback.append("Add symbols for stronger password")
    
    # Determine strength level
    if strength >= 6:
        strength_level = "VERY STRONG 💪"
    elif strength >= 4:
        strength_level = "STRONG ✓"
    elif strength >= 2:
        strength_level = "MEDIUM ⚠"
    else:
        strength_level = "WEAK ❌"
    
    return strength_level, feedback

def main():
    """Main function to run the password generator"""
    
    while True:
        # Get user preferences
        length, use_uppercase, use_lowercase, use_digits, use_symbols = get_user_preferences()
        
        # Generate password
        password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)
        
        if password is None:
            print("\n❌ Error: You must select at least one character type!")
            continue
        
        # Display results
        print("\n" + "="*50)
        print("GENERATED PASSWORD")
        print("="*50)
        print(f"\n🔑 Password: {password}")
        print(f"📏 Length: {len(password)} characters")
        
        # Show password strength
        strength, feedback = calculate_password_strength(password)
        print(f"💪 Strength: {strength}")
        
        if feedback:
            print("\n💡 Tips for stronger password:")
            for tip in feedback:
                print(f"   - {tip}")
        
        # Ask if user wants to generate another password
        print("\n" + "="*50)
        another = input("\nGenerate another password? (y/n): ").lower()
        
        if another != 'y':
            print("\n👋 Thanks for using Password Generator!")
            break

if __name__ == "__main__":
    main()
