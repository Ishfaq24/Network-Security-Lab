import socket

s=socket.socket(socket.AF_PACKET,socket.SOCK_RAW,socket.ntohs(3))

while True:
    packet=s.recvfrom(65565)
    print(packet)
