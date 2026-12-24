
# Password Generator

A secure and customizable password generator built using Python's secrets module.

## Features

- Generate passwords with custom lengths.
- Include uppercase letters.
- Include lowercase letters.
- Include numbers.
- Include special characters.
- Secure random generation using Python's secrets module.
- Guarantees at least one character from every selected category.
- Validates user input.
- Includes automated unit tests.

## Project Structure

```text
11_Password_Generator/
├── src/
│   ├── __init__.py
│   └── password_generator.py
├── tests/
│   └── test_password_generator.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10 or above.
- No external libraries required.

## Run the Application

```bash
python -m src.password_generator
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Example Output

```text
========== GENERATED PASSWORD ==========
G7@mP2#xQ9!a
Password length: 12
========================================
```

*The generated password will be different each time.*

## Python Concepts Used

- Object-oriented programming
- Classes and objects
- Python secrets module
- String module
- Conditional statements
- Loops
- Exception handling
- Input validation
- Unit testing

## Security

This project uses Python's cryptographically secure `secrets` module instead of the standard `random` module.

Generated passwords should be stored securely and never shared publicly.
