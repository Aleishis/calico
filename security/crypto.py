from cryptography.fernet import Fernet

def generateKey():
    with open("encryptionKey.txt","wb") as file:
        file.write(Fernet.generate_key())

def encrypt(*, plaintext) -> str:
    with open("encryptionKey.txt","rb") as file:
        encryptionKey = file.read()
    cipher = Fernet(encryptionKey)
    return cipher.encrypt(plaintext.encode())

def decrypt(*, ciphertext):
    with open("encryptionKey.txt","rb") as file:
        encryptionKey = file.read()
    cipher = Fernet(encryptionKey)
    return cipher.decrypt(ciphertext).decode()

