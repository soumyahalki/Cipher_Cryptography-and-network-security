# Emoji Caesar Cipher

# Emoji list for A–Z (26 emojis)
emoji_map = [
    "😀", "😁", "😂", "🤣", "😃", "😄", "😅", "😆", "😉", "😊",
    "😋", "😎", "😍", "😘", "🥰", "😗", "😙", "😚", "🙂", "🤗",
    "🤩", "🤔", "🤨", "😐", "😑", "😶"
]

# Create reverse mapping for decryption
reverse_emoji_map = {emoji_map[i]: chr(65 + i) for i in range(26)}

# Caesar Cipher Shift Value
SHIFT = 3

def caesar_encrypt(text):
    result = ""
    text = text.upper()
    for char in text:
        if char.isalpha():
            # Caesar cipher shift
            shifted_index = (ord(char) - 65 + SHIFT) % 26
            result += emoji_map[shifted_index]
        else:
            result += char  # keep spaces/punctuation
    return result

def caesar_decrypt(emoji_text):
    result = ""
    for ch in emoji_text:
        if ch in reverse_emoji_map:
            letter = reverse_emoji_map[ch]
            shifted_index = (ord(letter) - 65 - SHIFT) % 26
            result += chr(65 + shifted_index)
        else:
            result += ch
    return result

# --- Example Usage ---
plain_text = input("Enter your message to encrypt: ")
encrypted = caesar_encrypt(plain_text)
print("\n🔒 Encrypted (Emoji Cipher):  Untitled1:42  Ceaser.py:42 - Untitled-1:42", encrypted)

decrypted = caesar_decrypt(encrypted)
print("🔓 Decrypted (Original Text):  Untitled1:45  Ceaser.py:45 - Untitled-1:45", decrypted)