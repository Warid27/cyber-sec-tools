# rsa_decrypt.py
import sys
import math

try:
    from Crypto.Util.number import inverse, long_to_bytes
    CRYPTO_AVAILABLE = True
except ImportError:
    # Fallback implementation if pycryptodome is not installed
    CRYPTO_AVAILABLE = False
    
    def inverse(a, m):
        """Extended Euclidean Algorithm to find modular inverse."""
        def extended_gcd(a, b):
            if a == 0:
                return b, 0, 1
            gcd, x1, y1 = extended_gcd(b % a, a)
            x = y1 - (b // a) * x1
            y = x1
            return gcd, x, y
        
        gcd, x, _ = extended_gcd(a % m, m)
        if gcd != 1:
            raise ValueError("Modular inverse does not exist")
        return (x % m + m) % m
    
    def long_to_bytes(n):
        """Convert long integer to bytes."""
        if n == 0:
            return b'\x00'
        byte_length = (n.bit_length() + 7) // 8
        return n.to_bytes(byte_length, 'big')

def factor_modulus(n):
    """
    Factor the modulus N using trial division and Fermat's factorization method.
    For small N, this can work. For large N, more advanced methods are needed.
    """
    # Try trial division for small factors
    if n % 2 == 0:
        return 2, n // 2
    
    # Fermat's factorization method
    a = math.isqrt(n) + 1
    while True:
        b_squared = a * a - n
        b = math.isqrt(b_squared)
        
        if b * b == b_squared:
            p = a + b
            q = a - b
            if p * q == n:
                return p, q
        
        a += 1
        
        # Safety limit to prevent infinite loops
        if a > n:
            break
    
    # If Fermat's method fails, try trial division for small primes
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return i, n // i
    
    return None, None


def rsa_decrypt(ciphertext, n, e=None, p=None, q=None, d=None):
    """
    Decrypt RSA ciphertext using Factoring the Modulus N method.
    
    If p and q are not provided, attempts to factor n.
    If d (private key) is provided, uses it directly.
    Otherwise, calculates d from p, q, and e.
    """
    try:
        # Convert ciphertext to integer if it's a string
        if isinstance(ciphertext, str):
            # Try to parse as hex, decimal, or base64
            try:
                if ciphertext.startswith('0x'):
                    c = int(ciphertext, 16)
                elif all(c in '0123456789' for c in ciphertext):
                    c = int(ciphertext)
                else:
                    # Try base64
                    import base64
                    c = int.from_bytes(base64.b64decode(ciphertext), 'big')
            except:
                print("Error: Could not parse ciphertext. Please provide as integer (hex or decimal).")
                return None
        else:
            c = ciphertext
        
        # If d is provided, use it directly
        if d is not None:
            if isinstance(d, str):
                d = int(d)
            m = pow(c, d, n)
            return long_to_bytes(m).decode('utf-8', errors='ignore')
        
        # If p and q are not provided, try to factor n
        if p is None or q is None:
            print(f"\nAttempting to factor modulus N = {n}...")
            p, q = factor_modulus(n)
            
            if p is None or q is None:
                print("Error: Could not factor modulus N.")
                print("This method works best for small N values.")
                print("For large N, you may need:")
                print("  - Advanced factorization algorithms (Pollard's rho, etc.)")
                print("  - Online factorization tools")
                print("  - Or provide p and q directly")
                return None
            
            print(f"Successfully factored N:")
            print(f"  p = {p}")
            print(f"  q = {q}")
        
        # Calculate phi(n)
        phi_n = (p - 1) * (q - 1)
        
        # If e is not provided, try common values
        if e is None:
            common_e = [3, 5, 17, 65537]
            print(f"\nTrying common public exponents...")
            for exp in common_e:
                try:
                    d = inverse(exp, phi_n)
                    m = pow(c, d, n)
                    plaintext = long_to_bytes(m).decode('utf-8', errors='ignore')
                    if plaintext.isprintable() or len(plaintext) > 0:
                        print(f"\n✓ Success with e = {exp}")
                        print(f"  Private key d = {d}")
                        return plaintext
                except:
                    continue
            print("Error: Could not decrypt with common public exponents.")
            print("Please provide the public exponent e.")
            return None
        
        # Calculate private key d
        try:
            d = inverse(e, phi_n)
        except ValueError:
            print(f"Error: e = {e} is not coprime with phi(n) = {phi_n}")
            return None
        
        print(f"\nCalculated private key:")
        print(f"  d = {d}")
        print(f"  phi(n) = {phi_n}")
        
        # Decrypt
        m = pow(c, d, n)
        plaintext = long_to_bytes(m).decode('utf-8', errors='ignore')
        
        return plaintext
        
    except Exception as e:
        print(f"Error during decryption: {e}")
        return None


def rsa_decrypt_interactive():
    """
    Interactive function to decrypt RSA with user input.
    """
    print("\n--- RSA Decryption (Factoring the Modulus N) ---")
    
    # Get ciphertext
    ciphertext_input = input("Enter ciphertext (hex, decimal, or base64): ").strip()
    if not ciphertext_input:
        print("Error: Ciphertext cannot be empty.")
        return
    
    # Get modulus N
    n_input = input("Enter modulus N: ").strip()
    if not n_input:
        print("Error: Modulus N cannot be empty.")
        return
    
    try:
        n = int(n_input)
    except ValueError:
        print("Error: Modulus N must be a number.")
        return
    
    # Get public exponent e (optional)
    e_input = input("Enter public exponent e (or press Enter to try common values): ").strip()
    e = None
    if e_input:
        try:
            e = int(e_input)
        except ValueError:
            print("Warning: Invalid e value. Will try common values.")
    
    # Get p and q (optional, will try to factor if not provided)
    p_input = input("Enter prime p (or press Enter to factor N): ").strip()
    q_input = input("Enter prime q (or press Enter to factor N): ").strip()
    
    p = None
    q = None
    if p_input and q_input:
        try:
            p = int(p_input)
            q = int(q_input)
        except ValueError:
            print("Warning: Invalid p or q. Will attempt to factor N.")
    
    # Decrypt
    result = rsa_decrypt(ciphertext_input, n, e, p, q)
    
    if result:
        print(f"\n--- Decryption Result ---")
        print(f"Plaintext: {result}")
        print(f"Plaintext (hex): {result.encode('utf-8').hex()}")
    else:
        print("\nDecryption failed.")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 rsa_decrypt.py <CIPHERTEXT> <N> [e] [p] [q]")
        print("\nExample:")
        print("  python3 rsa_decrypt.py 12345 143 7")
        print("  python3 rsa_decrypt.py 12345 143 7 11 13")
        print("\nOr run without arguments for interactive mode:")
        print("  python3 rsa_decrypt.py")
        sys.exit(1)
    
    ciphertext = sys.argv[1]
    n = int(sys.argv[2])
    e = int(sys.argv[3]) if len(sys.argv) > 3 else None
    p = int(sys.argv[4]) if len(sys.argv) > 4 else None
    q = int(sys.argv[5]) if len(sys.argv) > 5 else None
    
    result = rsa_decrypt(ciphertext, n, e, p, q)
    
    if result:
        print(f"\nPlaintext: {result}")
    else:
        print("\nDecryption failed.")

