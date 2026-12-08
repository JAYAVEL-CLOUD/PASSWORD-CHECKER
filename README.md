# PASSWORD-CHECKER
A Python-based password strength checker with security analysis and recommendations.


🔐 Password Strength Checker

A beginner-friendly Python command-line tool that evaluates password strength, identifies common weaknesses and recommends improvements.

📑 Table of Contents
Overview
Features
Technologies Used
Project Structure
Installation
Usage
Sample Output
How It Works
Cloud Security Relevance
Screenshots
Future Improvements
Author
License
📖 Overview

Weak and predictable passwords are a common route to unauthorized account access. Password Strength Checker analyzes a password against a set of rules, scores it, classifies it as Weak, Moderate or Strong, and explains how to improve it.

The project demonstrates core Python programming concepts applied to a practical information security problem.

✨ Features
Feature	Description
📏 Length validation	Checks whether the password is long enough
🔠 Case detection	Detects uppercase and lowercase letters
🔢 Number detection	Checks for digits
🔣 Special character detection	Checks for symbols
🚫 Common password detection	Flags widely used passwords
🔁 Repeated character detection	Identifies repetition such as aaa
➡️ Sequential pattern detection	Identifies sequences such as 123 or abc
📊 Strength scoring	Calculates a score based on the checks
🏷️ Strength classification	Rates the password Weak, Moderate or Strong
💡 Security recommendations	Suggests specific improvements
💻 Interactive CLI	Runs directly in the terminal
🛠️ Technologies Used
Language: Python 3
Editor: Visual Studio Code
Operating system: Ubuntu Linux

Concepts applied: functions, conditional statements, loops, regular expressions, lists and string handling.

📂 Project Structure
text
password-strength-checker/
├── password_checker.py     # Main application
├── screenshots/            # Images used in this README
├── README.md               # Project documentation
└── LICENSE                 # MIT License
📥 Installation (Ubuntu Linux)

1. Install Python 3 and Git

bash
sudo apt update
sudo apt install python3 git

2. Verify the installation

bash
python3 --version
git --version

3. Clone the repository

bash
git clone https://github.com/YOUR_GITHUB_USERNAME/password-strength-checker.git
cd password-strength-checker
▶️ Usage (VS Code Terminal)
Open VS Code.
Select File → Open Folder and choose password-strength-checker.
Open the terminal with Terminal → New Terminal.
Run the program:
bash
python3 password_checker.py
Enter a test password when prompted.
Review the score, classification and recommendations.

⚠️ Security note: This is an educational project. Test it with sample passwords, not passwords you actually use.

🧪 Sample Output

Illustrative example. Exact wording and scores depend on the implementation.

text
========================================
       PASSWORD STRENGTH CHECKER
========================================
Enter a password: hello123

Score          : 2/7
Classification : Weak

Recommendations:
 - Use a longer password
 - Add uppercase letters
 - Add special characters
 - Avoid sequential patterns such as "123"
⚙️ How It Works
User enters password
Check length and charactertypes
Check common passwords
Check repeated andsequential patterns
Calculate score
Classify: Weak / Moderate /Strong
Show recommendations
Input: The user enters a password in the terminal.
Composition checks: The program checks length, letter case, numbers and special characters.
Weakness checks: It looks for common passwords, repeated characters and sequential patterns.
Scoring: The results of these checks determine a strength score.
Classification: The score maps to Weak, Moderate or Strong.
Feedback: The program lists recommendations for improvement.

Note: A "Strong" result means the password passed these checks. It does not guarantee that the password is unbreakable or has never been exposed in a breach.

☁️ Cloud Security Relevance

This is a local tool and does not connect to any cloud service. The ideas behind it do apply to cloud security:

Concept in this project	Cloud security connection
Password rules	IAM password policies in AWS, Microsoft Entra ID and Google identity services
Common password detection	Defence against password spraying and credential stuffing
Security recommendations	Remediation guidance, as given by cloud security posture tools
Strength evaluation	One part of identity and access management (IAM)

Strong passwords are only one layer. Cloud accounts should also use multi-factor authentication (MFA), least-privilege access and sign-in monitoring.

Modern guidance such as NIST SP 800-63B emphasizes password length and blocklists of compromised passwords over mandatory character-type rules. The composition checks here are intended for learning.

📸 Screenshots

Replace these placeholders with images of your program.

Program Start	Weak Password
Program start	Weak result
Moderate Password	Strong Password
Moderate result	Strong result
🚀 Future Improvements

The following are planned ideas and are not currently implemented.

[ ] Hide password input using getpass
[ ] Check breached passwords with the Have I Been Pwned k-anonymity API
[ ] Load common passwords from an external wordlist
[ ] Add entropy estimation
[ ] Add a secure password generator using secrets
[ ] Add unit tests and a GitHub Actions workflow
[ ] Containerize with Docker
[ ] Deploy as a serverless API (for example, AWS Lambda) with HTTPS and no password logging
[ ] Compare results against cloud IAM password policies
👤 Author

YOUR_NAME Aspiring Cloud Security Professional

GitHub: @YOUR_GITHUB_USERNAME
📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

⭐ If you find this project useful, consider giving it a star.
