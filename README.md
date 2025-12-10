# Crack Tools

A comprehensive Python toolkit for hash cracking, cipher analysis, and encryption/decryption tasks. This tool provides an interactive menu-driven interface for various cybersecurity and cryptography operations.

## Features

### Hash Tools
- **Hash Checker**: Analyze hash strings to identify the algorithm (MD5, SHA-1, SHA-256, SHA-384, SHA-512)
- **Hash Cracking**: Dictionary-based attacks on various hash algorithms
  - MD5
  - SHA-1
  - SHA-256
  - SHA-384
  - SHA-512

### Cipher Tools
- **Cipher Checker**: Analyze cipher text to identify cipher types (Caesar, ROT13, Atbash, Vigenère, etc.)
- **Decipher**: Decode various cipher types
  - Caesar Cipher (with all 26 shifts or specific shift)
  - ROT13
  - Atbash Cipher
  - Vigenère Cipher
  - Binary to Text
  - Hexadecimal to Text
  - Morse Code

### Encryption Tools
- **Encryption Checker**: Identify encryption/encoding types (Base64, Hex, URL encoding, hash types, etc.)
- **Decrypt**: Decrypt encoded/encrypted data
  - Base64 Decoding
  - RSA Decryption (using Factoring the Modulus N method)

## Installation

### Requirements
- Python 3.6 or higher
- Optional: `pycryptodome` for enhanced RSA decryption (falls back to built-in implementation if not available)

### Setup
1. Clone or download this repository
2. Ensure you have a wordlist file (e.g., `rockyou.txt`) in the project root directory for hash cracking
3. Run the main script:
   ```bash
   python crack_tools.py
   ```

## Usage

### Main Menu
```
===== This is crack tools =====

Select tools:
1. hash
2. cipher
3. encryption
4. close
```

### Hash Menu
```
Select hash tools:
1. check      - Analyze hash to identify algorithm
2. crack      - Crack hash using dictionary attack
```

**Crack Hash Submenu:**
```
Select crack_hash tools:
1. md5
2. sha1
3. sha256
4. sha384
5. sha512
```

### Cipher Menu
```
Select cipher tools:
1. check      - Analyze cipher text
2. decipher   - Decode cipher text
```

**Decipher Submenu:**
```
Select decipher tools:
1. caesar
2. rot13
3. atbash
4. vigenere
5. binary
6. hex
7. morse
```

### Encryption Menu
```
Select encryption tools:
1. check      - Analyze encryption/encoding type
2. decrypt    - Decrypt encoded/encrypted data
```

**Decrypt Submenu:**
```
Select decrypt tools:
1. base64
2. rsa
```

## Examples

### Hash Checking
```
Select tools: 1 (hash)
Select hash tools: 1 (check)
input hash: b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3

Output:
--- Hash Analysis ---
Hash String: b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3
Character Length: 40
Suggested Algorithm: SHA-1 (160 bits)
```

### Hash Cracking
```
Select tools: 1 (hash)
Select hash tools: 2 (crack)
Select crack_hash tools: 1 (md5)
input hash: 482c811da5d5b4bc6d497ffa98491e38

Output:
--- Starting MD5 Dictionary Attack on rockyou.txt ---
Target Hash: 482c811da5d5b4bc6d497ffa98491e38
🎉 HASH MATCH FOUND! 🎉
Original Password: password123
MD5 Hash:          482c811da5d5b4bc6d497ffa98491e38
```

### Caesar Cipher Deciphering
```
Select tools: 2 (cipher)
Select cipher tools: 2 (decipher)
Select decipher tools: 1 (caesar)
input hash: Khoor Zruog
Enter shift (0-25, or press Enter to try all): [Enter]

Output:
--- Caesar Cipher Decipher (All Shifts) ---
Cipher Text: Khoor Zruog

Shift  0: Khoor Zruog
Shift  1: Jgnnq Yqtnf
...
Shift  3: Hello World
...
```

### Base64 Decoding
```
Select tools: 3 (encryption)
Select encryption tools: 2 (decrypt)
Select decrypt tools: 1 (base64)
input hash: SGVsbG8gV29ybGQ=

Output:
--- Base64 Decoding Result ---
Encoded String: SGVsbG8gV29ybGQ=
Decoded Text (UTF-8): Hello World
```

### RSA Decryption
```
Select tools: 3 (encryption)
Select encryption tools: 2 (decrypt)
Select decrypt tools: 2 (rsa)

Enter ciphertext (hex, decimal, or base64): 12345
Enter modulus N: 143
Enter public exponent e (or press Enter to try common values): 7
Enter prime p (or press Enter to factor N): [Enter]
Enter prime q (or press Enter to factor N): [Enter]

Output:
Attempting to factor modulus N = 143...
Successfully factored N:
  p = 11
  q = 13
Calculated private key:
  d = 103
  phi(n) = 120

--- Decryption Result ---
Plaintext: Hello
```

## Tool Details

### Hash Checker (`tools/hash_checker.py`)
Analyzes hash strings by length to suggest the algorithm:
- 32 chars → MD5
- 40 chars → SHA-1
- 64 chars → SHA-256
- 96 chars → SHA-384
- 128 chars → SHA-512

### Hash Cracking Tools
All hash cracking tools use dictionary attacks with the `rockyou.txt` wordlist. They automatically search for the wordlist in the current directory or parent directory.

### Cipher Checker (`tools/cipher_checker.py`)
Performs frequency analysis and pattern detection to identify:
- Caesar/ROT13 ciphers
- Atbash cipher
- Vigenère cipher
- Substitution ciphers
- Morse code
- Binary/Hexadecimal encoding

### Decipher Tool (`tools/decipher.py`)
Supports multiple cipher types with appropriate decoding methods:
- **Caesar**: Can try all 26 shifts or use a specific shift
- **ROT13**: Special case of Caesar with shift 13
- **Atbash**: A↔Z, B↔Y substitution
- **Vigenère**: Requires a key
- **Binary/Hex/Morse**: Direct conversion to text

### Encryption Checker (`tools/encryption_checker.py`)
Identifies various encoding/encryption types:
- Base64 encoding
- Hexadecimal encoding
- URL encoding
- Hash types (MD5, SHA-1, SHA-256, etc.)
- Crypt hashes (bcrypt, MD5 crypt, SHA-256 crypt, SHA-512 crypt)

### RSA Decrypt (`tools/rsa_decrypt.py`)
Implements RSA decryption using **Factoring the Modulus N** method:
- Attempts to factor N using Fermat's factorization and trial division
- Works best for small to medium-sized moduli
- Supports interactive mode for easy input
- Tries common public exponents (3, 5, 17, 65537) if not provided
- Can accept p, q, e, or d directly

## File Structure

```
CyberSec/
├── crack_tools.py          # Main menu script
├── rockyou.txt             # Wordlist for hash cracking
├── README.md               # This file
└── tools/                  # Tool modules
    ├── hash_checker.py
    ├── crack_md5.py
    ├── crack_sha1.py
    ├── crack_sha256.py
    ├── crack_sha384.py
    ├── crack_sha512.py
    ├── base64_decode.py
    ├── encryption_checker.py
    ├── cipher_checker.py
    ├── decipher.py
    └── rsa_decrypt.py
```

## Notes

- **Wordlist**: The hash cracking tools require a wordlist file (`rockyou.txt`). Place it in the project root directory.
- **RSA Decryption**: The factoring method works best for small N values. For large moduli, you may need advanced factorization tools or provide p and q directly.
- **Caesar Cipher**: If you don't know the shift, the tool can try all 26 possibilities automatically.
- **Vigenère Cipher**: Requires the key to decrypt. The tool will prompt for it.

## License

This project is for educational and authorized security testing purposes only. Use responsibly and only on systems you own or have explicit permission to test.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

