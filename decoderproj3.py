import secrets
import string

def generate_password(length=8):
    
    characters = string.ascii_letters + string.digits

    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

def main():
    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("Please choose a password length of at least 4.")
            return

    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    password = generate_password(length)
    print(f"Your generated password is: {password}")

if __name__ == "__main__":
    main()

