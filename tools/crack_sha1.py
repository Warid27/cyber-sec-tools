# crack_sha1.py
import hashlib
import sys

# --- CONFIGURATION START ---
# The target SHA-1 hash (40 characters) you are trying to crack
# Replace the placeholder below with your actual hash: b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3
TARGET_HASH = "b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3" 

# Path to your wordlist file (e.g., rockyou.txt)
WORDLIST_PATH = "rockyou.txt" 
# --- CONFIGURATION END ---

def crack_sha1_hash(target_hash=None, wordlist_path="rockyou.txt"):
    """
    Performs a dictionary attack using SHA-1 hashing.
    """
    if target_hash is None:
        target_hash = TARGET_HASH
    
    # Adjust path if running from parent directory
    import os
    if not os.path.exists(wordlist_path):
        wordlist_path = os.path.join("..", wordlist_path)
    
    print(f"--- Starting SHA-1 Dictionary Attack on {wordlist_path} ---")
    print(f"Target Hash: {target_hash}")
    
    try:
        # Open the wordlist file. Using 'latin-1' is safer for general wordlists.
        with open(wordlist_path, 'r', encoding='latin-1', errors='ignore') as f:
            
            for line in f:
                # 1. Clean the word: remove trailing newline/spaces
                password = line.strip()
                
                # 2. Encode the password string to bytes and calculate the SHA-1 hash (The critical step!)
                hashed_password = hashlib.sha1(password.encode('utf-8')).hexdigest()
                
                # 3. Compare the generated hash to the target hash
                if hashed_password == target_hash:
                    print("\n🎉 HASH MATCH FOUND! 🎉")
                    print(f"Original Password: {password}")
                    print(f"SHA-1 Hash:        {hashed_password}")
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
    target_hash = TARGET_HASH
    wordlist_path = WORDLIST_PATH
    
    if len(sys.argv) > 1:
        target_hash = sys.argv[1]
    if len(sys.argv) > 2:
        wordlist_path = sys.argv[2]
    
    sys.exit(crack_sha1_hash(target_hash, wordlist_path))

