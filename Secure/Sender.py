from cryptography.fernet import Fernet
import sockets

import socket
from cryptography.fernet import Fernet

# Loads encryption key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)

HOST = '127.0.0.1'
PORT = 5000
FILENAME = "../example.json"

with open(FILENAME, "rb") as file:
    original_data = file.read()

encrypted_data = fernet.encrypt(original_data)
#Creates TCP Socket and sends encrypted file
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(encrypted_data)

print("Encrypted file sent securely.")
