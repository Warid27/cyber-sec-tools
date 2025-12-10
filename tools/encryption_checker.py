# encryption_checker.py
import sys
import re
import base64

def check_encryption_type(encrypted_string):
    """
    Analyzes an encrypted/encoded string to suggest the encryption or encoding type.
    """
    print(f"\n--- Encryption/Encoding Analysis ---")
    print(f"Input String: {encrypted_string}")
    print(f"Length: {len(encrypted_string)}")
    
    # Check for Base64 encoding
    base64_pattern = re.compile(r'^[A-Za-z0-9+/=]+$')
    if base64_pattern.match(encrypted_string):
        # Check if it ends with padding
        padding_count = encrypted_string.count('=')
        if padding_count <= 2:
            try:
                # Try to decode to verify it's valid base64
                base64.b64decode(encrypted_string)
                print("\n✓ Likely: Base64 Encoding")
                print("  - Character set: A-Z, a-z, 0-9, +, /, =")
                print("  - May end with padding (=)")
                return "Base64"
            except:
                pass
    
    # Check for Hex encoding
    hex_pattern = re.compile(r'^[0-9a-fA-F]+$')
    if hex_pattern.match(encrypted_string):
        if len(encrypted_string) % 2 == 0:
            print("\n✓ Likely: Hexadecimal Encoding")
            print("  - Character set: 0-9, a-f, A-F")
            print("  - Even number of characters")
            return "Hexadecimal"
    
    # Check for ROT13 (Caesar cipher variant)
    if len(encrypted_string) > 0 and all(c.isalpha() or c.isspace() for c in encrypted_string):
        print("\n? Possible: ROT13 or Caesar Cipher")
        print("  - Contains only alphabetic characters")
        return "ROT13/Caesar"
    
    # Check for URL encoding
    if '%' in encrypted_string:
        print("\n✓ Likely: URL Encoding")
        print("  - Contains % characters")
        return "URL Encoding"
    
    # Check for common hash patterns
    if len(encrypted_string) == 32:
        print("\n? Possible: MD5 Hash")
        print("  - 32 hexadecimal characters")
    elif len(encrypted_string) == 40:
        print("\n? Possible: SHA-1 Hash")
        print("  - 40 hexadecimal characters")
    elif len(encrypted_string) == 64:
        print("\n? Possible: SHA-256 Hash")
        print("  - 64 hexadecimal characters")
    elif len(encrypted_string) == 96:
        print("\n? Possible: SHA-384 Hash")
        print("  - 96 hexadecimal characters")
    elif len(encrypted_string) == 128:
        print("\n? Possible: SHA-512 Hash")
        print("  - 128 hexadecimal characters")
    
    # Check for common encryption patterns
    if encrypted_string.startswith('$2') or encrypted_string.startswith('$2a') or encrypted_string.startswith('$2b'):
        print("\n✓ Likely: bcrypt Hash")
        print("  - Starts with $2, $2a, or $2b")
        return "bcrypt"
    
    if encrypted_string.startswith('$1$'):
        print("\n✓ Likely: MD5 Crypt Hash")
        print("  - Starts with $1$")
        return "MD5 Crypt"
    
    if encrypted_string.startswith('$5$'):
        print("\n✓ Likely: SHA-256 Crypt Hash")
        print("  - Starts with $5$")
        return "SHA-256 Crypt"
    
    if encrypted_string.startswith('$6$'):
        print("\n✓ Likely: SHA-512 Crypt Hash")
        print("  - Starts with $6$")
        return "SHA-512 Crypt"
    
    # Check character distribution
    alphanumeric = sum(1 for c in encrypted_string if c.isalnum())
    special = len(encrypted_string) - alphanumeric
    
    print(f"\nCharacter Analysis:")
    print(f"  - Alphanumeric: {alphanumeric}")
    print(f"  - Special characters: {special}")
    
    # Generic suggestions
    print("\n--- Suggestions ---")
    print("If this is encoded:")
    print("  - Try base64 decoding")
    print("  - Try hex decoding")
    print("  - Try URL decoding")
    print("\nIf this is encrypted:")
    print("  - Check for common encryption algorithms (AES, DES, etc.)")
    print("  - May require a key or password")
    print("\nIf this is a hash:")
    print("  - Use hash_checker tool for more details")
    print("  - Use crack_hash tools to attempt dictionary attack")
    
    return "Unknown"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 encryption_checker.py <ENCRYPTED_STRING>")
        print("Example: python3 encryption_checker.py SGVsbG8gV29ybGQ=")
        sys.exit(1)
    
    encrypted_string = sys.argv[1]
    check_encryption_type(encrypted_string)

