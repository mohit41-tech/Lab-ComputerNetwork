import socket

# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(('localhost', 12345))

# Send message
client.send("Hello from TCP Client!".encode())

# Receive response
data = client.recv(1024).decode()
print("Server:", data)

# Close connection
client.close()