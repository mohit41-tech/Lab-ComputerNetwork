import socket
import struct

GROUP = "239.1.1.1"
PORT = 5004

receiver = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM,
    socket.IPPROTO_UDP
)

receiver.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

receiver.bind(("", PORT))

membership = struct.pack(
    "4s4s",
    socket.inet_aton(GROUP),
    socket.inet_aton("0.0.0.0")
)

receiver.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_ADD_MEMBERSHIP,
    membership
)

print("Joined multicast group")

while True:
    data, addr = receiver.recvfrom(1024)
    print("Received:", data.decode())