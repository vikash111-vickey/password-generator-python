
import secrets
import string


class PasswordGenerator:

    def __init__(
        self,
        length,
        use_uppercase=True,
        use_lowercase=True,
        use_digits=True,
        use_special=True
    ):
        self.length = length
        self.use_uppercase = use_uppercase
        self.use_lowercase = use_lowercase
        self.use_digits = use_digits
        self.use_special = use_special

    def validate_options(self):
        if not isinstance(self.length, int) or isinstance(self.length, bool):
            raise ValueError("Password length must be an integer.")

        if self.length < 4:
            raise ValueError("Password length must be at least 4.")

        if self.length > 128:
            raise ValueError("Password length cannot exceed 128.")

        if not any([
            self.use_uppercase,
            self.use_lowercase,
            self.use_digits,
            self.use_special
        ]):
            raise ValueError("Select at least one character type.")

    def generate_password(self):
        self.validate_options()

        character_sets = []

        if self.use_uppercase:
            character_sets.append(string.ascii_uppercase)

        if self.use_lowercase:
            character_sets.append(string.ascii_lowercase)

        if self.use_digits:
            character_sets.append(string.digits)

        if self.use_special:
            character_sets.append("!@#$%^&*()-_=+[]{}?")

        # Ensure at least one character from each selected set.
        password = [
            secrets.choice(characters)
            for characters in character_sets
        ]

        all_characters = "".join(character_sets)

        # Fill the remaining password length.
        for _ in range(self.length - len(password)):
            password.append(secrets.choice(all_characters))

        # Securely shuffle the password characters.
        for i in range(len(password) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            password[i], password[j] = password[j], password[i]

        return "".join(password)


def main():
    print("\n========== PASSWORD GENERATOR ==========")

    try:
        length = int(input("Enter password length (4-128): "))

        print("\nSelect character types:")
        print("1. Uppercase letters")
        print("2. Lowercase letters")
        print("3. Numbers")
        print("4. Special characters")

        uppercase = input("Include uppercase? (y/n): ").strip().lower()
        lowercase = input("Include lowercase? (y/n): ").strip().lower()
        digits = input("Include numbers? (y/n): ").strip().lower()
        special = input("Include special characters? (y/n): ").strip().lower()

        choices = [uppercase, lowercase, digits, special]

        if any(choice not in ("y", "n") for choice in choices):
            print("Invalid selection. Enter only y or n.")
            return

        generator = PasswordGenerator(
            length=length,
            use_uppercase=uppercase == "y",
            use_lowercase=lowercase == "y",
            use_digits=digits == "y",
            use_special=special == "y"
        )

        password = generator.generate_password()

        print("\n========== GENERATED PASSWORD ==========")
        print(password)
        print("Password length:", len(password))
        print("========================================")

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
