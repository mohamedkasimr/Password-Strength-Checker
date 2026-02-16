🔐 Password Strength Analyzer

A modern Python-based Password Strength Checker built using CustomTkinter.
This application evaluates password strength in real-time, calculates entropy, and checks whether a password has been compromised using the Have I Been Pwned API.

🚀 Features

* 🔍 Real-time password strength analysis
* 📊 Entropy-based strength calculation
* ✅ Live validation of password criteria:
* Minimum 8 characters
* Uppercase letter
* Lowercase letter
* Digit
* Special character
* 🌐 Secure breach check using SHA-1 hashing (k-anonymity model)
* 🎨 Modern dark-themed UI (CustomTkinter)
* 📈 Visual progress bar indicator
* 🔄 Reset functionality

🛠 Technologies Used

* Python 3.x
* CustomTkinter (Modern UI Framework)
* Requests (API communication)
* Hashlib (SHA-1 hashing)
* Threading (Non-blocking API calls)
* Math (Entropy calculation)

🔐 Security Implementation

This application uses:

* SHA-1 hashing before sending data
* Only the first 5 characters of the hash are sent to the API
* Full password is never transmitted
* Uses the **k-anonymity model** for privacy

This ensures secure password verification without exposing sensitive data.

📊 Strength Evaluation Logic

Password strength is calculated using:

* Rule-based validation
* Shannon entropy calculation
