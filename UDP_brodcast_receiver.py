import socket

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

receiver.bind(("", 5002))

print("Receiver waiting for broadcast...")

while True:
    data, addr = receiver.recvfrom(1024)

    print("Message from", addr, ":", data.decode())