import socket

# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind IP address and port
server.bind(('localhost', 12345))

# Listen for client connection
server.listen(1)
print("TCP Server is waiting for connection...")

# Accept client connection
conn, addr = server.accept()
print("Connected to:", addr)

# Receive message
data = conn.recv(1024).decode()
print("Client:", data)

# Send response
conn.send("Hello from TCP Server!".encode())

# Close connection
conn.close()
server.close()