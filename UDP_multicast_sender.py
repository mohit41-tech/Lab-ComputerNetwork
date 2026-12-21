import socket

GROUP = "239.1.1.1"
PORT = 5004

sender = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM,
    socket.IPPROTO_UDP
)

sender.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_MULTICAST_TTL,
    1
)

message = input("Enter multicast message: ")

sender.sendto(message.encode(), (GROUP, PORT))

print("Multicast message sent")

sender.close()