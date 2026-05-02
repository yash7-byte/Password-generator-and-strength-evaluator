# 🛡️ SecurePass CLI
**A Cryptographically Secure Password Generator & Strength Evaluator**

Built by a team of 4 for the 2nd Year B.Tech CSE Project.

---

## 🚀 Overview
SecurePass CLI is a terminal-based tool that generates high-security passwords. Unlike standard generators that use pseudo-random numbers, this tool utilizes the **Python `secrets` module**, which is designed for cryptography.

## ✨ Key Features
- **CS-PRNG:** Uses OS-level entropy for true randomness.
- **Strength Analysis:** Calculates real-time password entropy.
- **Modern UI:** Built with the `Rich` library for a professional terminal experience.
- **Auto-Copy:** Automatically copies the generated password to your clipboard.

## 🧠 The Math Behind the Security
To prove the strength of our passwords, we implement the **Shannon Entropy** formula:
$$H = L \times \log_2(N)$$
Where:
* $L$ = Length of the password.
* $N$ = Size of the character pool (Lowercase + Uppercase + Digits + Symbols).

A password with $>60$ bits of entropy is considered highly resistant to brute-force attacks.

## 🛠️ Installation & Usage
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/password-generator-cli.git](https://github.com/YOUR_USERNAME/password-generator-cli.git)
   cd password-generator-cli
