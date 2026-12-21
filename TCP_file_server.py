import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5003))
server.listen(1)

print("File server waiting...")

conn, addr = server.accept()

print("Client connected:", addr)

with open("sample.txt", "rb") as file:
    while True:
        data = file.read(1024)

        if not data:
            break

        conn.sendall(data)

conn.shutdown(socket.SHUT_WR)

print("File sent successfully")

conn.close()
server.close()