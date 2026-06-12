import socket

def main():
    print("Starting client....")

    controlSocket = None
    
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

        ip = userParts[1]
        port = userParts[2]

        try: #make sure port is a number   
            port = int(userParts[2])
        except:
            print("Port must be a number.")
            continue
        
        if userInput == "quit":
            print("Quitting client...")
            break
        
        
        print("You typed:", userInput)

if __name__ == "__main__":
    main()