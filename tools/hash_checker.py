# hash_checker.py

import sys

def analyze_hash(hash_string):
    """
    Analyzes the length of a hash string to suggest the algorithm.
    """
    length = len(hash_string)
    
    # Common hash lengths
    hash_map = {
        32: "MD5 (128 bits)",
        40: "SHA-1 (160 bits)",
        64: "SHA-256 (256 bits)",
        96: "SHA-384 (384 bits)",
        128: "SHA-512 (512 bits)",
    }
    
    algorithm = hash_map.get(length, "Unknown/Non-Standard")

    print(f"--- Hash Analysis ---")
    print(f"Hash String: {hash_string}")
    print(f"Character Length: {length}")
    print(f"Suggested Algorithm: {algorithm}")
    
    if length == 40:
        print("\nACTION: This is likely SHA-1. You should use hashlib.sha1() for cracking.")

if __name__ == "__main__":
    # Check if a hash was provided as a command-line argument
    if len(sys.argv) < 2:
        print("Usage: python3 hash_checker.py <HASH_STRING>")
        print("Example: python3 hash_checker.py b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3")
        sys.exit(1)
    
    # The hash string is the second argument (sys.argv[1])
    input_hash = sys.argv[1]
    analyze_hash(input_hash)
