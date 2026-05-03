import random
import string

def generate_password(length, letters=True, digits=True, symbols=True):
    chars = ''
    if letters:
        chars += string.ascii_letters
    if digits:
        chars += string.digits
    if symbols:
        chars += string.punctuation
    if not chars:
        return "Error: Select at least one type!"
    return ''.join(random.choice(chars) for _ in range(length))

print("🔐 Secure Password Generator")
while True:
    # Get valid length first
    length = None
    while length is None:
        try:
            length_input = input("\nLength (8-32): ")
            length = int(length_input)
            if not 8 <= length <= 32:
                print("Must be 8-32 chars.")
                length = None
        except ValueError:
            print("Enter a number.")

    # Get options
    letters = input("Letters? (y/n): ").lower() == 'y'
    digits = input("Digits? (y/n): ").lower() == 'y'
    symbols = input("Symbols? (y/n): ").lower() == 'y'

    # Generate & show
    password = generate_password(length, letters, digits, symbols)
    print(f"\n✅ Password: {password}")
    print("💾 Copy & save securely!")

    # Continue?
    if input("Another? (y/n): ").lower() != 'y':
        break

print("👋 Thanks!")