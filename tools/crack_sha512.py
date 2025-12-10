# crack_sha512.py
import hashlib
import sys
import os

def crack_sha512_hash(target_hash=None, wordlist_path="rockyou.txt"):
    """
    Performs a dictionary attack using SHA-512 hashing.
    """
    # Adjust path if running from parent directory
    if not os.path.exists(wordlist_path):
        wordlist_path = os.path.join("..", wordlist_path)
    
    print(f"--- Starting SHA-512 Dictionary Attack on {wordlist_path} ---")
    print(f"Target Hash: {target_hash}")
    
    # Optional check to verify hash length (for a 128-character SHA-512 hash)
    if len(target_hash) != 128:
        print(f"WARNING: The target hash is {len(target_hash)} characters long. SHA-512 hashes are typically 128 characters.")

    try:
        # Open the wordlist file. Using 'latin-1' is safer for general wordlists.
        with open(wordlist_path, 'r', encoding='latin-1', errors='ignore') as f:
            
            for line in f:
                # 1. Clean the word: remove trailing newline/spaces
                password = line.strip()
                
                # 2. Encode the password string to bytes and calculate the SHA-512 hash
                hashed_password = hashlib.sha512(password.encode('utf-8')).hexdigest()
                
                # 3. Compare the generated hash to the target hash
                if hashed_password == target_hash:
                    print("\n🎉 HASH MATCH FOUND! 🎉")
                    print(f"Original Password: {password}")
                    print(f"SHA-512 Hash:      {hashed_password}")
                    # Exit successfully once the password is found
                    return 0 
            
            # This line executes if the loop finishes without finding a match
            print("\n😔 Password not found in the wordlist.")
            return 1

    except FileNotFoundError:
        print(f"\nError: The wordlist file '{wordlist_path}' was not found.")
        print("Please ensure the file is in the same directory or update the wordlist_path variable.")
        return 1
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        return 1

if __name__ == "__main__":
    target_hash = None
    wordlist_path = "rockyou.txt"
    
    if len(sys.argv) > 1:
        target_hash = sys.argv[1]
    if len(sys.argv) > 2:
        wordlist_path = sys.argv[2]
    
    if target_hash is None:
        print("Usage: python3 crack_sha512.py <TARGET_HASH> [wordlist_path]")
        sys.exit(1)
    
    sys.exit(crack_sha512_hash(target_hash, wordlist_path))

