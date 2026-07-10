import json
import random
import string

FILE_NAME = "passwords.json"

# Load saved passwords
try:
    with open(FILE_NAME, "r") as file:
        passwords = json.load(file)
except FileNotFoundError:
    passwords = {}

# Generate Password
def generate_password(length):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Generate Password")
    print("2. Save Password")
    print("3. View Passwords")
    print("4. Update Password")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        length = int(input("Enter password length: "))
        password = generate_password(length)
        print("Generated Password:", password)

    elif choice == "2":
        website = input("Enter Website: ")
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        passwords[website] = {
            "Username": username,
            "Password": password
        }

        with open(FILE_NAME, "w") as file:
            json.dump(passwords, file, indent=4)

        print("Password Saved Successfully!")

    elif choice == "3":
        if passwords:
            for website, details in passwords.items():
                print("\nWebsite:", website)
                print("Username:", details["Username"])
                print("Password:", details["Password"])
        else:
            print("No passwords saved.")

    elif choice == "4":
        website = input("Enter Website to Update: ")

        if website in passwords:
            new_password = input("Enter New Password: ")
            passwords[website]["Password"] = new_password

            with open(FILE_NAME, "w") as file:
                json.dump(passwords, file, indent=4)

            print("Password Updated Successfully!")
        else:
            print("Website not found.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")
