import socket

target = input("Enter IP adress: ")

ports = [21,22,80,443]

for port in ports:
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target,port))
    if result == 0:
        print(f"port {port} is OPEN")
    else:
        print(f"port {port} is CLOSE")
        s.close()    