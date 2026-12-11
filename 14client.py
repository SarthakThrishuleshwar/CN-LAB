import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 65432))

filename = input("Enter filename: ")
s.sendall(filename.encode())

data = s.recv(4096).decode()
print(data)

s.close()
