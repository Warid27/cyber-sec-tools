# cipher_checker.py
import sys
import string
import re

def check_cipher_type(cipher_text):
    """
    Analyzes a cipher text to suggest the cipher type.
    """
    print(f"\n--- Cipher Analysis ---")
    print(f"Cipher Text: {cipher_text}")
    print(f"Length: {len(cipher_text)}")
    
    # Check if text contains only letters
    is_alpha_only = all(c.isalpha() or c.isspace() for c in cipher_text)
    has_uppercase = any(c.isupper() for c in cipher_text)
    has_lowercase = any(c.islower() for c in cipher_text)
    has_numbers = any(c.isdigit() for c in cipher_text)
    has_special = any(c in string.punctuation for c in cipher_text)
    
    print(f"\nCharacter Analysis:")
    print(f"  - Alphabetic only: {is_alpha_only}")
    print(f"  - Contains uppercase: {has_uppercase}")
    print(f"  - Contains lowercase: {has_lowercase}")
    print(f"  - Contains numbers: {has_numbers}")
    print(f"  - Contains special chars: {has_special}")
    
    suggestions = []
    
    # Caesar Cipher detection
    if is_alpha_only:
        suggestions.append("Caesar Cipher")
        suggestions.append("ROT13 (special case of Caesar)")
        print("\n✓ Likely: Caesar Cipher or ROT13")
        print("  - Contains only alphabetic characters")
        print("  - Try decipher.py with Caesar cipher")
    
    # Atbash Cipher detection
    if is_alpha_only:
        suggestions.append("Atbash Cipher")
        print("  - Could also be Atbash Cipher")
        print("  - Try decipher.py with Atbash cipher")
    
    # Vigenère Cipher detection
    if is_alpha_only and len(cipher_text) > 10:
        suggestions.append("Vigenère Cipher")
        print("  - Could be Vigenère Cipher (requires key)")
        print("  - Try decipher.py with Vigenère cipher")
    
    # Substitution Cipher detection
    if is_alpha_only:
        suggestions.append("Substitution Cipher")
        print("  - Could be Substitution Cipher")
        print("  - Requires frequency analysis or key")
    
    # Check for patterns that suggest specific ciphers
    if has_numbers and not has_special:
        print("\n? Possible: Numeric Cipher")
        print("  - Contains numbers")
        suggestions.append("Numeric Cipher")
    
    # Check for Morse code pattern
    morse_pattern = re.compile(r'^[.\-/\s]+$')
    if morse_pattern.match(cipher_text):
        print("\n✓ Likely: Morse Code")
        print("  - Contains only dots, dashes, and spaces")
        suggestions.append("Morse Code")
    
    # Check for binary
    binary_pattern = re.compile(r'^[01\s]+$')
    if binary_pattern.match(cipher_text):
        print("\n✓ Likely: Binary Encoding")
        print("  - Contains only 0s and 1s")
        suggestions.append("Binary Encoding")
    
    # Check for hex
    hex_pattern = re.compile(r'^[0-9a-fA-F\s]+$')
    if hex_pattern.match(cipher_text) and len(cipher_text.replace(' ', '')) % 2 == 0:
        print("\n? Possible: Hexadecimal Encoding")
        print("  - Contains hex characters")
        suggestions.append("Hexadecimal")
    
    # Frequency analysis for substitution ciphers
    if is_alpha_only and len(cipher_text) > 5:
        # Count letter frequencies
        letter_freq = {}
        for char in cipher_text.lower():
            if char.isalpha():
                letter_freq[char] = letter_freq.get(char, 0) + 1
        
        if letter_freq:
            most_common = sorted(letter_freq.items(), key=lambda x: x[1], reverse=True)[:3]
            print(f"\nMost common letters: {', '.join([f'{c}({f})' for c, f in most_common])}")
            print("  - In English, 'e' is most common")
            print("  - Use this for frequency analysis")
    
    # Suggestions
    print("\n--- Suggestions ---")
    if suggestions:
        print("Detected possible cipher types:")
        for suggestion in set(suggestions):
            print(f"  - {suggestion}")
    else:
        print("No specific cipher type detected.")
    
    print("\nRecommended actions:")
    print("  1. Try decipher.py with different cipher types")
    print("  2. For Caesar cipher, try all 26 shifts")
    print("  3. For substitution ciphers, use frequency analysis")
    print("  4. Check if it's a combination of encoding + cipher")
    
    return suggestions

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 cipher_checker.py <CIPHER_TEXT>")
        print("Example: python3 cipher_checker.py 'Khoor Zruog'")
        sys.exit(1)
    
    cipher_text = sys.argv[1]
    check_cipher_type(cipher_text)

