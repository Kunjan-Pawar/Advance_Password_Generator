# Password Generator

A simple Python-based password generator that creates secure passwords based on user-specified length and complexity levels. It also includes a password strength checker to evaluate the generated password's security.

## Features

- **Customizable Length**: Generate passwords of any desired length.
- **Complexity Levels**: Choose from 4 levels of complexity:
  - Level 1: Lowercase letters only
  - Level 2: Lowercase and uppercase letters
  - Level 3: Letters and digits
  - Level 4: Letters, digits, and special characters
- **Strength Evaluation**: Automatically checks and rates the password strength (Very Weak, Weak, Medium, Strong, Very Strong).
- **User-Friendly Interface**: Interactive command-line prompts for easy use.

## Requirements

- Python 3.x

## Installation

1. Clone or download the repository.
2. Ensure Python 3.x is installed on your system.

## Usage

1. Run the script using Python:
   ```
   python password_generator.py
   ```

2. Follow the prompts:
   - Enter the desired password length (e.g., 12).
   - Select a complexity level (1-4) based on the options provided.

3. The program will generate a password and display its strength.

### Example

```
-----Welcome to the Password Generator!-----

Enter the password length: 12

Select complexity level:
1 - Lowercase letters only
2 - Lowercase and Uppercase letters
3 - Lowercase, Uppercase letters and Digits
4 - Lowercase, Uppercase letters, Digits and Special Characters

Enter the complexity level (1-4): 4

Generated Password: aB3!kL9@mN2$pQ
Password Strength: Strong
```

## How It Works

- **Password Generation**: Uses Python's `random` module to select characters from the specified character sets based on the complexity level.
- **Strength Checking**: Evaluates the password based on length (minimum 8 characters) and the presence of lowercase letters, uppercase letters, digits, and special characters.

## License

This project is open-source and available under the MIT License.