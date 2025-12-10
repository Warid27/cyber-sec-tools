# decipher.py
import sys
import string

def caesar_decipher(cipher_text, shift=None):
    """
    Deciphers text using Caesar cipher.
    If shift is None, tries all 26 possible shifts.
    """
    if shift is not None:
        # Single shift
        result = ""
        for char in cipher_text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = (ord(char) - base - shift) % 26
                result += chr(base + shifted)
            else:
                result += char
        return result
    else:
        # Try all shifts
        results = []
        for s in range(26):
            deciphered = caesar_decipher(cipher_text, s)
            results.append((s, deciphered))
        return results


def rot13_decipher(cipher_text):
    """
    Deciphers ROT13 (Caesar cipher with shift 13).
    """
    return caesar_decipher(cipher_text, 13)


def atbash_decipher(cipher_text):
    """
    Deciphers Atbash cipher (A->Z, B->Y, etc.).
    """
    result = ""
    for char in cipher_text:
        if char.isalpha():
            if char.isupper():
                result += chr(ord('Z') - (ord(char) - ord('A')))
            else:
                result += chr(ord('z') - (ord(char) - ord('a')))
        else:
            result += char
    return result


def vigenere_decipher(cipher_text, key):
    """
    Deciphers Vigenère cipher with a given key.
    """
    result = ""
    key = key.upper()
    key_index = 0
    
    for char in cipher_text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            key_char = key[key_index % len(key)]
            key_shift = ord(key_char) - ord('A')
            
            # Decipher: subtract the key shift
            shifted = (ord(char) - base - key_shift) % 26
            result += chr(base + shifted)
            
            key_index += 1
        else:
            result += char
    
    return result


def binary_decipher(binary_text):
    """
    Deciphers binary string to text.
    """
    # Remove spaces and split into 8-bit chunks
    binary_clean = binary_text.replace(' ', '').replace('\n', '')
    
    try:
        # Convert binary to text
        result = ""
        for i in range(0, len(binary_clean), 8):
            byte = binary_clean[i:i+8]
            if len(byte) == 8:
                decimal = int(byte, 2)
                result += chr(decimal)
        return result
    except:
        return "Error: Invalid binary format"


def hex_decipher(hex_text):
    """
    Deciphers hexadecimal string to text.
    """
    # Remove spaces
    hex_clean = hex_text.replace(' ', '').replace('\n', '')
    
    try:
        # Convert hex to bytes then to text
        bytes_data = bytes.fromhex(hex_clean)
        return bytes_data.decode('utf-8', errors='ignore')
    except:
        return "Error: Invalid hex format"


def morse_decipher(morse_text):
    """
    Deciphers Morse code to text.
    """
    morse_dict = {
        '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
        '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
        '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
        '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
        '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
        '--..': 'Z',
        '-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4',
        '.....': '5', '-....': '6', '--...': '7', '---..': '8', '----.': '9',
        '/': ' ', ' ': ''
    }
    
    words = morse_text.split(' / ')
    if len(words) == 1:
        words = morse_text.split('/')
    
    result = ""
    for word in words:
        letters = word.split()
        for letter in letters:
            result += morse_dict.get(letter, '?')
        result += " "
    
    return result.strip()


def decipher(cipher_text, cipher_type, key=None):
    """
    Main decipher function that routes to appropriate decipher method.
    """
    cipher_type = cipher_type.lower()
    
    if cipher_type == "caesar":
        if key is not None:
            try:
                shift = int(key)
                result = caesar_decipher(cipher_text, shift)
                print(f"\n--- Caesar Cipher Decipher (Shift {shift}) ---")
                print(f"Cipher Text: {cipher_text}")
                print(f"Deciphered: {result}")
                return result
            except ValueError:
                print("Error: Shift must be a number (0-25)")
                return None
        else:
            # Try all shifts
            results = caesar_decipher(cipher_text, None)
            print(f"\n--- Caesar Cipher Decipher (All Shifts) ---")
            print(f"Cipher Text: {cipher_text}\n")
            for shift, deciphered in results:
                print(f"Shift {shift:2d}: {deciphered}")
            return results
    
    elif cipher_type == "rot13":
        result = rot13_decipher(cipher_text)
        print(f"\n--- ROT13 Decipher ---")
        print(f"Cipher Text: {cipher_text}")
        print(f"Deciphered: {result}")
        return result
    
    elif cipher_type == "atbash":
        result = atbash_decipher(cipher_text)
        print(f"\n--- Atbash Decipher ---")
        print(f"Cipher Text: {cipher_text}")
        print(f"Deciphered: {result}")
        return result
    
    elif cipher_type == "vigenere":
        if key is None:
            print("Error: Vigenère cipher requires a key")
            return None
        result = vigenere_decipher(cipher_text, key)
        print(f"\n--- Vigenère Decipher ---")
        print(f"Cipher Text: {cipher_text}")
        print(f"Key: {key}")
        print(f"Deciphered: {result}")
        return result
    
    elif cipher_type == "binary":
        result = binary_decipher(cipher_text)
        print(f"\n--- Binary Decipher ---")
        print(f"Binary: {cipher_text}")
        print(f"Deciphered: {result}")
        return result
    
    elif cipher_type == "hex":
        result = hex_decipher(cipher_text)
        print(f"\n--- Hexadecimal Decipher ---")
        print(f"Hex: {cipher_text}")
        print(f"Deciphered: {result}")
        return result
    
    elif cipher_type == "morse":
        result = morse_decipher(cipher_text)
        print(f"\n--- Morse Code Decipher ---")
        print(f"Morse: {cipher_text}")
        print(f"Deciphered: {result}")
        return result
    
    else:
        print(f"Error: Unknown cipher type '{cipher_type}'")
        print("Supported types: caesar, rot13, atbash, vigenere, binary, hex, morse")
        return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 decipher.py <CIPHER_TYPE> <CIPHER_TEXT> [KEY]")
        print("\nCipher Types:")
        print("  caesar   - Caesar cipher (optional: shift 0-25, or omit for all shifts)")
        print("  rot13    - ROT13 cipher")
        print("  atbash   - Atbash cipher")
        print("  vigenere - Vigenère cipher (requires key)")
        print("  binary   - Binary to text")
        print("  hex      - Hexadecimal to text")
        print("  morse    - Morse code to text")
        print("\nExamples:")
        print("  python3 decipher.py caesar 'Khoor Zruog'")
        print("  python3 decipher.py caesar 'Khoor Zruog' 3")
        print("  python3 decipher.py rot13 'Uryyb Jbeyq'")
        print("  python3 decipher.py atbash 'Zgyzhs'")
        print("  python3 decipher.py vigenere 'LXFOPVEFRNHR' KEY")
        sys.exit(1)
    
    cipher_type = sys.argv[1]
    cipher_text = sys.argv[2]
    key = sys.argv[3] if len(sys.argv) > 3 else None
    
    decipher(cipher_text, cipher_type, key)

