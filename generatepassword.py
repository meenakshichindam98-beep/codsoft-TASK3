import random
import string

def generate_password(length):
    """
    Generates a strong, random password of the specified length.
    """
    # Define the sets of characters to include in the password
    characters = (
        string.ascii_uppercase +  # A-Z
        string.ascii_lowercase +  # a-z
        string.digits +           # 0-9
        string.punctuation        # !@#$%^&*() etc.
    )
    
    # Check if the desired length is valid
    if length <= 0:
        return "Error: Password length must be a positive number."
    
    # Ensure the password meets minimum complexity requirements
    # The following lines guarantee at least one of each type, if length allows.
    if length >= 4:
        # 1. Guarantee at least one of each type
        password_list = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]
        
        # 2. Fill the rest of the password length with random choices
        remaining_length = length - len(password_list)
        password_list += random.choices(characters, k=remaining_length)
        
        # 3. Shuffle the list to randomize the position of the guaranteed characters
        random.shuffle(password_list)
        
        # 4. Join the list into a final string
        password = "".join(password_list)
        
    else:
        # If length is too short (e.g., 1, 2, or 3), just generate a random string
        password = "".join(random.choices(characters, k=length))
        
    return password

def password_generator_app():
    """
    Main function to handle user input and display the generated password.
    """
    print("--- Python Random Password Generator ---")
    
    try:
        # 1. User Input: Prompt for desired length
        desired_length = int(input("Enter the desired length of the password (e.g., 12): "))
        
        # 2. Generate Password
        password = generate_password(desired_length)
        
        # 3. Display the Password
        print("\nGenerated Password:")
        print(password)
        print("\n--- Generation Complete ---")
        
    except ValueError:
        print("\nError: Invalid input. Please enter a whole number for the password length.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Run the application
if __name__ == "__main__":
    password_generator_app()