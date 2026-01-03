import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(('127.0.0.1', 65432))

message = "Hello, TCP!"
print('syn: '+message)
client_socket.sendall(message.encode())

data = client_socket.recv(1024)
print('syn+ack: '+data.decode())

message = "I start send the data\n"
print('ack: '+message)
client_socket.sendall(message.encode())

while True:
    message = input("send some thing: ")
    client_socket.sendall(message.encode())
    if(message == 'end'):
        print('\nsyn: end')
        break
    data = client_socket.recv(1024)
    if data.decode() == 'r':
        print('resend')
        continue
    print("ack for "+message+" is "+data.decode())

data = client_socket.recv(1024)
print('syn+ack: '+data.decode())

message = 'Thank you'
print('ack: '+message)
client_socket.sendall(message.encode())

data = client_socket.recv(1024)
print('finish: '+data.decode())

data = client_socket.recv(1024)
print('\nRcevied datas: '+data.decode())

client_socket.close()
