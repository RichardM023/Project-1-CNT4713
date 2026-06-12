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

            clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            try:
                clientSocket.connect((clientIp, clientPort)) # creating inital connection socket
                clientSocket.sendall(userInput.encode())

                serverResponse = clientSocket.recv(1024).decode()

                serverMessage = serverResponse.splitlines()

                if serverMessage[0] == "200": #checking for server response confirmation
                    dataPort = int(serverMessage[-1])

                    print(serverMessage[0], "status code received. Starting data connection on port", dataPort)

                    dataSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #creating data connection socket
                    dataSocket.connect((clientIp, dataPort))

                    print("Data connection established")

                    dataResponse = dataSocket.recv(1024).decode()
                    print(dataResponse)

                else:
                    print("500 status code received.")

            except OSError:
                print("could not connect to server.")
                clientSocket.close()
        
        else:
            print("Unknown command.")
        
if __name__ == "__main__":
    main()