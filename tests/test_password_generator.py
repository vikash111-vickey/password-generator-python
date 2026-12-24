
import unittest
import string

from src.password_generator import PasswordGenerator


class TestPasswordGenerator(unittest.TestCase):

    def test_password_length(self):
        generator = PasswordGenerator(12)
        password = generator.generate_password()

        self.assertEqual(len(password), 12)

    def test_uppercase_characters(self):
        generator = PasswordGenerator(
            10,
            use_uppercase=True,
            use_lowercase=False,
            use_digits=False,
            use_special=False
        )

        password = generator.generate_password()

        self.assertTrue(all(char in string.ascii_uppercase for char in password))

    def test_lowercase_characters(self):
        generator = PasswordGenerator(
            10,
            use_uppercase=False,
            use_lowercase=True,
            use_digits=False,
            use_special=False
        )

        password = generator.generate_password()

        self.assertTrue(all(char in string.ascii_lowercase for char in password))

    def test_digits_only(self):
        generator = PasswordGenerator(
            10,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=True,
            use_special=False
        )

        password = generator.generate_password()

        self.assertTrue(all(char in string.digits for char in password))

    def test_special_characters_only(self):
        generator = PasswordGenerator(
            10,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_special=True
        )

        password = generator.generate_password()

        allowed = "!@#$%^&*()-_=+[]{}?"
        self.assertTrue(all(char in allowed for char in password))

    def test_all_character_types_included(self):
        generator = PasswordGenerator(20)
        password = generator.generate_password()

        self.assertTrue(any(c in string.ascii_uppercase for c in password))
        self.assertTrue(any(c in string.ascii_lowercase for c in password))
        self.assertTrue(any(c in string.digits for c in password))
        self.assertTrue(any(c in "!@#$%^&*()-_=+[]{}?" for c in password))

    def test_minimum_length(self):
        generator = PasswordGenerator(3)

        with self.assertRaises(ValueError):
            generator.generate_password()

    def test_maximum_length(self):
        generator = PasswordGenerator(129)

        with self.assertRaises(ValueError):
            generator.generate_password()

    def test_no_character_type_selected(self):
        generator = PasswordGenerator(
            10,
            False,
            False,
            False,
            False
        )

        with self.assertRaises(ValueError):
            generator.generate_password()

    def test_invalid_length_type(self):
        generator = PasswordGenerator("ten")

        with self.assertRaises(ValueError):
            generator.generate_password()


if __name__ == "__main__":
    unittest.main()
