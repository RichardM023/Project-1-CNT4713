def main():
    print("Starting client....")

    
    while True:
        userInput = input("> ").strip()

        if userInput == "":
            continue
        if userInput == "quit":
            print("Quitting client...")
            break
        
        
        print("You typed:", userInput)

if __name__ == "__main__":
    main()