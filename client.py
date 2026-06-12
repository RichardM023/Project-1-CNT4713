import socket

def main():
    print("Starting client....")

    clientSocket = None
    
    while True:
        userInput = input("> ").strip()

        if userInput == "":
            continue

        userParts = userInput.split()
        command = userParts[0].lower()

        if command == "quit":
            print ("status code received.")
            break

        if command == "connect":
            if len(userParts) != 3:
                print("connect <ip> <port>")
                continue

            clientIp = userParts[1]

            try:
                clientPort = int(userParts[2])
            except ValueError:
                print("Port must be a number.")
                continue

            print("IP:", clientIp)
            print("Port:", clientPort)

            clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            try:
                clientSocket.connect((clientIp, clientPort))

                print("TCP Socket created")
                print("Connected to server")

                clientSocket.send(userInput.endcode())

                serverResponse = clientSocket.recv(1024)
                print(serverResponse.decode())

            except OSError:
                print("could not connect to server.")
                clientSocket.close()
        
        else:
            print("Unknown command.")
        
if __name__ == "__main__":
    main()