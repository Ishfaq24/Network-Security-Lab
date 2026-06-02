# Caesar Cipher
def caesar_encrypt(text, shift):
    result=""
    for c in text:
        if c.isalpha():
            start=ord('A') if c.isupper() else ord('a')
            result += chr((ord(c)-start+shift)%26+start)
        else:
            result += c
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# Vigenere Cipher
def vigenere_encrypt(text,key):
    result=""
    key=key.upper()
    for i,ch in enumerate(text.upper()):
        if ch.isalpha():
            shift=ord(key[i%len(key)])-65
            result += chr((ord(ch)-65+shift)%26+65)
    return result

def vigenere_decrypt(text,key):
    result=""
    key=key.upper()
    for i,ch in enumerate(text.upper()):
        shift=ord(key[i%len(key)])-65
        result += chr((ord(ch)-65-shift)%26+65)
    return result

print("Caesar:", caesar_encrypt("HELLO",3))
print("Vigenere:", vigenere_encrypt("HELLO","KEY"))
