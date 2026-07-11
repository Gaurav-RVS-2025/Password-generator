import random
import string

def generate_password(length, use_letters=True, use_digits=True, use_symbols=True):
    character_pool = ""
    if use_letters:
        character_pool += string.ascii_letters
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    if not character_pool:
        return "Error! You must select at least one character type."

    # Generate a random password from the character pool
    password = "".join(random.choice(character_pool) for _ in range(length))
    return password

def main():
    print("=" * 40)
    print("      ROBUST PASSWORD GENERATOR      ")
    print("=" * 40)

    while True:
        try:
            length = int(input("\nEnter the desired password length: "))
            if length <= 0:
                print("Please enter a positive integer greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")

    # Complexity customization
    print("\nCustomize Complexity Settings:")
    include_letters = input("Include letters? (y/n): ").strip().lower() != 'n'
    include_digits = input("Include numbers? (y/n): ").strip().lower() != 'n'
    include_symbols = input("Include symbols/special characters? (y/n): ").strip().lower() != 'n'

    password = generate_password(length, include_letters, include_digits, include_symbols)

    print("\n" + "-" * 40)
    print(f"Generated Password: {password}")
    print("-" * 40)

if __name__ == "__main__":
    main()