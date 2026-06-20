import getpass

print("Welcome to the Caesar Cipher Encryption Program")

txt = getpass.getpass("Enter the Text to encrypt:")
secret_key = int(input("Enter the Shift:"))

encrypted_text = ""

for char in txt:

    if char.isalpha():
        if char.islower():
            cipher_char = chr((ord(char) - 97 + secret_key) % 26 +97)
            encrypted_text = encrypted_text + cipher_char
        else:
            cipher_char = chr((ord(char) - 65 + secret_key) % 26 + 65)
            encrypted_text = encrypted_text + cipher_char
    else:
        cipher_char = char
        encrypted_text = encrypted_text + cipher_char




decrypted_text = ""

for char in encrypted_text:

    if char.isalpha():
        if char.islower():
            cipher_char = chr((ord(char) - 97 - secret_key) % 26 +97)
            decrypted_text = decrypted_text + cipher_char
        else:
            cipher_char = chr((ord(char) - 65 - secret_key) % 26 + 65)
            decrypted_text = decrypted_text + cipher_char
    else:
        cipher_char = char
        decrypted_text = decrypted_text + cipher_char



print("Here we completed the encryption and decryption of the text using Caesar Cipher") 

pswd = getpass.getpass("Enter the password to see the original text and secret key:")
if pswd == "ElevenX@11":                                                                            # In production, never hardcode passwords!
    print("Password is correct. Here is the original text and secret key: \n", txt, secret_key)
    print("Encrypted Text: ", encrypted_text)
    print("Decrypted Text: ", decrypted_text)
else:
    print("Incorrect password. Access denied.")
