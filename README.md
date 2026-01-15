# DevTools Assignment - Secure Registration Portal Automation

This repository contains an automated Python solution for bypassing the security mechanisms of the Secure Registration Portal.

## 🎯 Objective
Automate the registration process for a simulated portal protected by multiple layers of security, including:
- 🛡️ **Anti-Bot Protections**: Integrity handshakes and device fingerprinting.
- 🔐 **Cryptographic Challenges**: Math proofs, sequence proofs, and hash chains.
- 🌍 **Geo-Validation**: IP-based country and timezone enforcement.
- 🔑 **Secure Credentials**: Client-side AES encryption and strict timing windows.

## 🛠️ Solution Overview
The `solve.py` script dynamically handles the entire registration flow:
1.  **Integrity Handshake**: Establishes a secure session with the server.
2.  **Challenge Response**: Solves randomized arithmetic and cryptographic puzzles.
3.  **Device Spoofing**: Simulates valid WebGL and Canvas fingerprints.
4.  **Encryption**: Implements client-side AES encryption (CBC mode) matching the browser's logic.
5.  **Geo-Compliance**: Adapts requests to match the required geographical parameters (e.g., India/Kolkata).
6.  **Flag Retrieval**: Successfully registers a user and extracts the final CTF flag.

## 🚀 Usage

### Prerequisites
- Python 3.x
- `requests`
- `pycryptodome`

### Installation
```bash
pip install requests pycryptodome
```

### Running the Exploit
```bash
python solve.py
```

## 📸 Proof of Success
The script successfully registers a new user with the username `automation_test_2025` and retrieves the flag.

**Flag:** `CTF{Advanced_Python_Automation_Master_2025}`

![Registration Success](success_screenshot.png)

## 🧩 Technical Details
- **AES Details:** Uses a hardcoded key (`CandidateTestKey`) and IV (`CandidateTest_IV`) extracted from the client-side JavaScript.
- **Hashing:** Credential proofs generate an MD5 hash using a hex-encoded secret key found in the source code.
- **Timing:** Strict timing windows are respected during independent validation steps.
