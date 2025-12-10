#!/usr/bin/env python3
# crack_tools.py - Main menu for hash cracking tools

import sys
import os

# Add tools directory to path
tools_dir = os.path.join(os.path.dirname(__file__), 'tools')
sys.path.insert(0, tools_dir)

from hash_checker import analyze_hash
from crack_md5 import crack_md5_hash
from crack_sha1 import crack_sha1_hash
from crack_sha256 import crack_sha256_hash
from crack_sha384 import crack_sha384_hash
from crack_sha512 import crack_sha512_hash
from base64_decode import decode_base64
from encryption_checker import check_encryption_type
from cipher_checker import check_cipher_type
from decipher import decipher
from rsa_decrypt import rsa_decrypt_interactive


def show_main_menu():
    """Display the main menu."""
    print("\n" + "=" * 30)
    print("This is crack tools")
    print("=" * 30)
    print("\nSelect tools:")
    print("1. hash")
    print("2. cipher")
    print("3. encryption")
    print("4. close")


def show_hash_menu():
    """Display the hash submenu."""
    print("\nSelect hash tools:")
    print("1. check")
    print("2. crack")


def show_hash_crack_menu():
    """Display the hash crack submenu."""
    print("\nSelect crack_hash tools:")
    print("1. md5")
    print("2. sha1")
    print("3. sha256")
    print("4. sha384")
    print("5. sha512")


def show_cipher_menu():
    """Display the cipher submenu."""
    print("\nSelect cipher tools:")
    print("1. check")
    print("2. decipher")


def show_decipher_menu():
    """Display the decipher submenu."""
    print("\nSelect decipher tools:")
    print("1. caesar")
    print("2. rot13")
    print("3. atbash")
    print("4. vigenere")
    print("5. binary")
    print("6. hex")
    print("7. morse")


def show_encryption_menu():
    """Display the encryption submenu."""
    print("\nSelect encryption tools:")
    print("1. check")
    print("2. decrypt")


def show_decrypt_menu():
    """Display the decrypt submenu."""
    print("\nSelect decrypt tools:")
    print("1. base64")
    print("2. rsa")


def get_wordlist_path():
    """Get the wordlist path, checking both current directory and parent directory."""
    wordlist_path = "rockyou.txt"
    if not os.path.exists(wordlist_path):
        # Try parent directory
        parent_path = os.path.join("..", wordlist_path)
        if os.path.exists(parent_path):
            return parent_path
    return wordlist_path


def main():
    """Main function to run the crack tools menu."""
    while True:
        show_main_menu()
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "1":
            # hash menu
            show_hash_menu()
            hash_choice = input("\nEnter your choice: ").strip()
            
            if hash_choice == "1":
                # hash check
                input_hash = input("\ninput hash: ").strip()
                if input_hash:
                    analyze_hash(input_hash)
                else:
                    print("Error: Hash cannot be empty.")
            
            elif hash_choice == "2":
                # hash crack
                show_hash_crack_menu()
                crack_choice = input("\nEnter your choice: ").strip()
                
                if crack_choice in ["1", "2", "3", "4", "5"]:
                    input_hash = input("\ninput hash: ").strip()
                    if not input_hash:
                        print("Error: Hash cannot be empty.")
                        continue
                    
                    wordlist_path = get_wordlist_path()
                    
                    if crack_choice == "1":
                        crack_md5_hash(input_hash, wordlist_path)
                    elif crack_choice == "2":
                        crack_sha1_hash(input_hash, wordlist_path)
                    elif crack_choice == "3":
                        crack_sha256_hash(input_hash, wordlist_path)
                    elif crack_choice == "4":
                        crack_sha384_hash(input_hash, wordlist_path)
                    elif crack_choice == "5":
                        crack_sha512_hash(input_hash, wordlist_path)
                else:
                    print("Invalid choice. Please select 1-5.")
            else:
                print("Invalid choice. Please select 1 or 2.")
        
        elif choice == "2":
            # cipher menu
            show_cipher_menu()
            cipher_choice = input("\nEnter your choice: ").strip()
            
            if cipher_choice == "1":
                # cipher check
                input_string = input("\ninput hash: ").strip()
                if input_string:
                    check_cipher_type(input_string)
                else:
                    print("Error: Input cannot be empty.")
            
            elif cipher_choice == "2":
                # decipher
                show_decipher_menu()
                decipher_choice = input("\nEnter your choice: ").strip()
                
                if decipher_choice in ["1", "2", "3", "4", "5", "6", "7"]:
                    input_string = input("\ninput hash: ").strip()
                    if not input_string:
                        print("Error: Input cannot be empty.")
                        continue
                    
                    key = None
                    if decipher_choice == "1":
                        # Caesar - ask for shift (optional)
                        shift_input = input("Enter shift (0-25, or press Enter to try all): ").strip()
                        if shift_input:
                            try:
                                key = int(shift_input)
                            except ValueError:
                                print("Error: Shift must be a number. Trying all shifts instead.")
                                key = None
                    elif decipher_choice == "4":
                        # Vigenère - requires key
                        key = input("Enter key: ").strip()
                        if not key:
                            print("Error: Vigenère cipher requires a key.")
                            continue
                    
                    cipher_types = {
                        "1": "caesar",
                        "2": "rot13",
                        "3": "atbash",
                        "4": "vigenere",
                        "5": "binary",
                        "6": "hex",
                        "7": "morse"
                    }
                    
                    decipher(input_string, cipher_types[decipher_choice], key)
                else:
                    print("Invalid choice. Please select 1-7.")
            else:
                print("Invalid choice. Please select 1 or 2.")
        
        elif choice == "3":
            # encryption menu
            show_encryption_menu()
            encryption_choice = input("\nEnter your choice: ").strip()
            
            if encryption_choice == "1":
                # encryption check
                input_string = input("\ninput hash: ").strip()
                if input_string:
                    check_encryption_type(input_string)
                else:
                    print("Error: Input cannot be empty.")
            
            elif encryption_choice == "2":
                # decrypt
                show_decrypt_menu()
                decrypt_choice = input("\nEnter your choice: ").strip()
                
                if decrypt_choice == "1":
                    # base64
                    input_string = input("\ninput hash: ").strip()
                    if input_string:
                        decode_base64(input_string)
                    else:
                        print("Error: Input cannot be empty.")
                
                elif decrypt_choice == "2":
                    # rsa
                    rsa_decrypt_interactive()
                else:
                    print("Invalid choice. Please select 1 or 2.")
            else:
                print("Invalid choice. Please select 1 or 2.")
        
        elif choice == "4":
            # close
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
