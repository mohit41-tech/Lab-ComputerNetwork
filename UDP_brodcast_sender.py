import socket

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

message = input("Enter broadcast message: ")

sender.sendto(message.encode(), ("255.255.255.255", 5002))

print("Broadcast sent")

sender.close()