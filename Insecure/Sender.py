import socket

HOST = "127.0.0.1"
PORT = 5000
FILENAME =  "../example.json"

with open(FILENAME, "rb") as file:
    data = file.read()

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.connect((HOST,PORT))
    s.sendall(data)
print("File sent without Encryption")