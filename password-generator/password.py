import random
import string

print("🔐 Password Generator")

while True:
    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits + string.punctuation

    password = "".join(random.choice(characters) for _ in range(length))

    print("\nGenerated Password:", password)

    again = input("\nGenerate another password? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for using Password Generator 👋")
        break