import socket

# Create UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Send message
client.sendto("Hello from UDP Client!".encode(), ('localhost', 12345))

# Receive response
data, addr = client.recvfrom(1024)
print("Server:", data.decode())

# Close socket
client.close()