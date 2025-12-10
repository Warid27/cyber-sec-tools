# crack_md5.py
import hashlib
import sys
import os

def crack_md5_hash(target_hash, wordlist_path="rockyou.txt"):
    """
    Performs a dictionary attack using MD5 hashing.
    """
    # Adjust path if running from parent directory
    if not os.path.exists(wordlist_path):
        wordlist_path = os.path.join("..", wordlist_path)
    
    print(f"--- Starting MD5 Dictionary Attack on {wordlist_path} ---")
    print(f"Target Hash: {target_hash}")
    
    try:
        with open(wordlist_path, 'r', encoding='latin-1', errors='ignore') as f:
            for line in f:
                # 1. Strip the newline character (\n)
                password = line.strip()
                
                # 2. Calculate the MD5 hash
                hashed_password = hashlib.md5(password.encode('utf-8')).hexdigest()
                
                # 3. Compare the generated hash to the target hash
                if hashed_password == target_hash:
                    print("\n🎉 HASH MATCH FOUND! 🎉")
                    print(f"Original Password: {password}")
                    print(f"MD5 Hash:          {hashed_password}")
                    return 0
            
            # This line executes if the loop finishes without finding a match
            print("\n😔 Password not found in the wordlist.")
            return 1

    except FileNotFoundError:
        print(f"Error: The file '{wordlist_path}' was not found.")
        return 1
    except Exception as e:
        print(f"An error occurred: {e}")
        return 1

if __name__ == "__main__":
    # The leaked MD5 hash we are trying to find the password for
    target_hash = "482c811da5d5b4bc6d497ffa98491e38"
    wordlist_path = "rockyou.txt"
    
    if len(sys.argv) > 1:
        target_hash = sys.argv[1]
    if len(sys.argv) > 2:
        wordlist_path = sys.argv[2]
    
    sys.exit(crack_md5_hash(target_hash, wordlist_path))
