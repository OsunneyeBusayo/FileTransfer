import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((HOST,PORT))
    s.listen(1)
    conn, addr = s.accept()
    with conn:
        data = conn.recv(4096)

with open("received_insecure.txt", "wb") as file:
    file.write(data)

print("File received without encryption.")
