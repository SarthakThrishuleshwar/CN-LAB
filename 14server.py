import socket
import os

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1", 65432))
s.listen(1)

print("Server is waiting for connection...")

conn, addr = s.accept()
print("Client connected:", addr)

filename = conn.recv(1024).decode()

if os.path.isfile(filename):
    with open(filename, "r") as f:
        data = f.read()
    conn.sendall(data.encode())
else:
    conn.sendall("File not found".encode())

conn.close()
s.close()
