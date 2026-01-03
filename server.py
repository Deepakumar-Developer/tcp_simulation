import socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(('127.0.0.1', 65432)) 

server_socket.listen()
print("Server is waiting for a connection...")

conn, addr = server_socket.accept()
print(f"Connected by {addr}")

data = conn.recv(1024)
print(f"syn: {data.decode()}")
    
message = 'Tell Client'
print('syn+ack :'+message);
conn.sendall(message.encode())

data = conn.recv(1024)
print(f"ack: {data.decode()}")
    
print('\nClient start send the data')
datas = [];
while True:
    data = conn.recv(1024)
    if data.decode() == 'end':
        print('\nsyn: '+data.decode())
        break
    print(f"data: {data.decode()}")
    message = input('Ack the '+data.decode()+': ')
    if message != 'r':
        datas.append(data.decode())
    conn.sendall(message.encode())
        
message = 'Ok you end the task'
print('syn+ack: '+message)
conn.sendall(message.encode())

data = conn.recv(1024)
print(f"ack: {data.decode()}")
    
message = 'Thank you'
print('finish: '+message)
conn.sendall(message.encode())

print("\nAll datas = "+' '.join(datas))
conn.sendall(' '.join(datas).encode())

conn.close()
