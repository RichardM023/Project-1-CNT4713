import socket


serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

serverSocket.bind(("127.0.0.1", 8991))
serverSocket.listen()

dataServerSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
dataServerSocket.bind(("127.0.0.1", 9000))
dataServerSocket.listen()

while True:

    print("Test server is waiting...")

    clientSocket, clientAddress = serverSocket.accept()

    print("Client connected:", clientAddress)

    message = clientSocket.recv(1024).decode()

    print("Client sent:", message)

    clientSocket.sendall("200\n\n9000".encode())

    dataClientSocket, dataClientAddress = dataServerSocket.accept()

    print("Data connection from:", dataClientAddress)

    dataClientSocket.sendall("200\n\n Dataport connection successful".encode())

    clientSocket.close()
    dataClientSocket.close()