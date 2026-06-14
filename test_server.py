import socket
#
serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSocket.bind(("127.0.0.1", 8991))
serverSocket.listen()

dataServerSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
dataServerSocket.bind(("127.0.0.1", 9000))
dataServerSocket.listen()

print("Test server is waiting...")

while True:
    clientSocket, clientAddress = serverSocket.accept()
    print("Control connection from:", clientAddress)

    # Receive connect command
    message = clientSocket.recv(1024).decode()
    print("Client sent:", message)

    # Tell client which data port to use
    clientSocket.sendall("200\n\n9000".encode())

    # Accept data connection
    dataClientSocket, dataClientAddress = dataServerSocket.accept()
    print("Data connection from:", dataClientAddress)

    # Wait for login command on control socket
    loginMessage = clientSocket.recv(1024).decode()
    print("Login Requested by:", loginMessage)

    if loginMessage.startswith("login "):
        dataClientSocket.sendall("200".encode())
    else:
        dataClientSocket.sendall("500".encode())

    whoMessage = clientSocket.recv(1024).decode()
    print("Who requested. Sending users.", whoMessage)

    if whoMessage == "who":
        dataClientSocket.sendall("200\n\nalice, bob".encode())
    else:
        dataClientSocket.sendall("500".encode())    

    broadcastMessage = clientSocket.recv(1024).decode()
    print("Client sent:", broadcastMessage)

    if broadcastMessage.startswith("broadcast "):
        messageText = broadcastMessage[len("broadcast "):]

        dataClientSocket.sendall(("200\n\nBroadcast\nalice\n"+ messageText).encode()) #sever message[1] is a blank line
        
    else:
        dataClientSocket.sendall("500".encode())

    privateMessage = clientSocket.recv(1024).decode()
    print("Client sent:", privateMessage)

    if privateMessage.startswith("private "):
        dataClientSocket.sendall("200".encode())
    else:
        dataClientSocket.sendall("500".encode())

        clientSocket.close()
        dataClientSocket.close()