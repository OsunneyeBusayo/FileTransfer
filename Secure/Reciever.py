import socket
from cryptography.fernet import Fernet

# Load encryption key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

fernet = Fernet(key)

HOST = '127.0.0.1'
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    conn, addr = s.accept()

    with conn:
        print(f"Connected by {addr}")
        encrypted_data = conn.recv(4096)

# Decrypt data
decrypted_data = fernet.decrypt(encrypted_data)

with open("../Secure/received_secure.txt", "wb") as file:
    file.write(decrypted_data)

print("File received and decrypted successfully.")
