import socket

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind IP address and port
server.bind(('localhost', 12345))

print("UDP Server is waiting for message...")

# Receive message
data, addr = server.recvfrom(1024)
print("Client:", data.decode())

# Send response
server.sendto("Hello from UDP Server!".encode(), addr)

# Close socket
server.close()