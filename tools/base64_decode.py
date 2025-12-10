# base64_decode.py
import base64
import sys

def decode_base64(encoded_string):
    """
    Decodes a base64 encoded string.
    """
    try:
        # Try to decode the base64 string
        decoded_bytes = base64.b64decode(encoded_string)
        
        # Try to decode as UTF-8 first
        try:
            decoded_text = decoded_bytes.decode('utf-8')
            print(f"\n--- Base64 Decoding Result ---")
            print(f"Encoded String: {encoded_string}")
            print(f"Decoded Text (UTF-8): {decoded_text}")
            print(f"Decoded Bytes (hex): {decoded_bytes.hex()}")
            return decoded_text
        except UnicodeDecodeError:
            # If UTF-8 fails, show as hex or raw bytes
            print(f"\n--- Base64 Decoding Result ---")
            print(f"Encoded String: {encoded_string}")
            print(f"Decoded Bytes (hex): {decoded_bytes.hex()}")
            print(f"Decoded Bytes (raw): {decoded_bytes}")
            print("\nNote: Result is not valid UTF-8 text.")
            return decoded_bytes
            
    except Exception as e:
        print(f"\nError: Failed to decode base64 string.")
        print(f"Error message: {e}")
        print("\nMake sure the input is a valid base64 encoded string.")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 base64_decode.py <BASE64_STRING>")
        print("Example: python3 base64_decode.py SGVsbG8gV29ybGQ=")
        sys.exit(1)
    
    encoded_string = sys.argv[1]
    decode_base64(encoded_string)

