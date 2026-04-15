import socket
import threading
host = "127.0.0.1"
port = 12345

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host,port))
server.listen()

clients = []
nick_names = []

def broadcast(msg):
    for client in clients:
        client.send(msg)

def handle(client):
    while True:
        try:
            msg = client.recv(1024)
            broadcast(msg)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nick_names = nick_names[index]
            nick_names.remove(nick_names)
            broadcast(f"{nick_names} left the chat!".encode('utf-8'))
            break

def receive():
    print("Server running...")

    while True:
        client, address = server.accept()
        print(f"Connected with {address}")

        client.send("NICK".encode('utf-8'))
        nick_names = client.recv(1024).decode('utf-8')

        nick_names.append(nick_names)
        clients.append(client)

        print(f"NICKNAME: {nick_names}")
        broadcast(f"{nick_names} joined the chat!".encode('utf-8'))
        client.send("connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()
