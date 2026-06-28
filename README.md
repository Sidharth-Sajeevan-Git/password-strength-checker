# 🔐 Password Strength Checker

A Python CLI tool that analyzes password strength in real time — built as part of an internship project.

## Features

- **Strength score** from 1 (Very Weak) to 5 (Very Strong) with a visual bar
- **6 security criteria** — length, uppercase, lowercase, digits, special characters, and no repeated sequences
- **Entropy calculation** in bits (mathematical measure of unpredictability)
- **Crack time estimate** assuming a fast offline attack (10 billion guesses/second)
- **Common password detection** — flags passwords like `password`, `123456`, etc.
- **Secure input** — password is hidden while typing using `getpass`
- Zero external dependencies — pure Python standard library

## Demo

```
  🔐 Password Strength Checker
  Type 'q' to quit  |  Input is hidden by default

  Enter password:

  Password Strength Report
  ────────────────────────────────────────
  ██████████████████████░░░░░░░░
  Strong  (score 4/5)

  Criteria
    ✔  At least 12 characters
    ✔  Uppercase letter (A–Z)
    ✔  Lowercase letter (a–z)
    ✔  At least one number
    ✔  Special character (!@#…)
    ✘  No 3+ repeated characters

  Stats
    Length   : 14 characters
    Entropy  : 91.8 bits
    Crack time (offline, 10B guesses/s): Centuries+
```

## Getting Started

### Requirements

- Python 3.7 or higher
- No external packages needed

### Run it

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/password-strength-checker.git
cd password-strength-checker

# Run the tool
python password_checker.py
```

## How the Score Works

| Score | Label       | Meaning                                      |
|-------|-------------|----------------------------------------------|
| 1     | Very Weak   | Common password or fewer than 2 criteria met |
| 2     | Weak        | 2 criteria met                               |
| 3     | Fair        | 3 criteria met                               |
| 4     | Strong      | 4 criteria met                               |
| 5     | Very Strong | All 6 criteria met                           |

## Entropy & Crack Time

Entropy is calculated as:

```
entropy = len(password) × log₂(pool_size)
```

Where `pool_size` is the number of unique character types used (lowercase = 26, uppercase = 26, digits = 10, symbols = 32).

Crack time assumes **10 billion guesses per second** — a realistic estimate for a modern GPU-based offline attack.

## What I Learned

- How to apply real-world security concepts like entropy and character pool sizing
- Working with Python's `re`, `math`, and `getpass` standard library modules
- Designing clean CLI output with ANSI color codes
- Writing modular, readable Python code

## Project Structure

```
password-strength-checker/
│
├── password_checker.py   # Main CLI tool
└── README.md             # This file
```

## Author

Built by [Your Name] as part of an internship project.

## License

MIT