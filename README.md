# Password Strength Analyzer

A cybersecurity-focused tool that evaluates password strength using entropy calculations, detects weak passwords via dictionary attacks, and provides actionable suggestions to improve security.

---

## Overview

Weak passwords are one of the most common causes of security breaches. This project analyzes passwords using multiple techniques:

* Entropy-based strength calculation
* Detection of commonly used passwords (dictionary attack simulation)
* Pattern-based weakness detection
* Intelligent suggestions for stronger passwords

---

## Features

* **Entropy Calculation**
  Measures password strength using information entropy

* **Dictionary Attack Detection**
  Checks password against a dataset of **5000+ commonly used passwords**

* **Pattern Recognition**
  Detects weak patterns like:

  * `password123`
  * `admin@123`
  * `qwerty2024`

* **Smart Suggestions**
  Recommends improvements such as:

  * Increasing length
  * Adding uppercase/lowercase
  * Including numbers and special characters

* **CLI-Based Interface**
  Simple and fast command-line interaction

---

## Tech Stack

* **Language:** Python
* **Concepts Used:**

  * Cybersecurity fundamentals
  * Entropy calculation
  * Dictionary attack simulation
  * Pattern matching
  * Modular programming

---

## Project Structure

```
password-strength-analyzer
│
├── main.py                 # Main program (CLI interface)
├── entropy.py              # Entropy calculation logic
├── dictionary_check.py     # Common password detection
├── suggestions.py          # Password improvement suggestions
├── common_passwords.txt    # Dataset (5000+ passwords)
└── README.md
```

---

##  Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/ShravaniSonigra/Password-Strength-Analyzer.git
```

2. Navigate to the project folder:

```bash
cd Password-Strength-Analyzer
```

3. Run the program:

```bash
python3 main.py
```

---

## Example Output

```
--- Password Strength Analyzer ---

Enter password: admin123

--- Password Analysis Report ---
Length: 8
Entropy: 37.60 bits
Strength: Moderate

⚠ This is a commonly used password!

Suggestions:
- Increase password length to at least 12 characters
- Add special characters like @#$%
```

---

## How It Works

### 1. Entropy Calculation

Password strength is calculated using:

Entropy = log₂(charset_size ^ password_length)

---

### 2. Dictionary Check

* Passwords are stored in a **set (O(1) lookup)**
* Efficient detection of weak/common passwords

---

### 3. Pattern Detection

Checks if password contains common substrings from known weak passwords

---

## Security Concepts Demonstrated

* Password entropy
* Dictionary attacks
* Brute-force resistance
* Secure password practices

---

## Future Improvements

* Crack time estimation
* Web-based interface (Flask)
* Colored CLI output
* Integration with real breach datasets

---

## Author

**Shravani Sonigra**
Computer Engineering Student

---

## Why This Project?

This project demonstrates:

* Practical implementation of cybersecurity concepts
* Clean modular coding practices
* Efficient data handling using sets
* Real-world password attack simulations

---
