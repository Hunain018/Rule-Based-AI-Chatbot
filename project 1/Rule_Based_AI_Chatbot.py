while True:
    a = input("enter your  messsage: ").lower()

    if a == "hi" or a == "hello":
        print("Hello! how can i help you")

    elif a == "how are you":
        print(" I am fine and how are you")

    elif a == "what is your name":
        print("my name is AI Chatbot")

    elif a == "thanks":
        print("you are welcome")

    elif a == "bye" or a == "exit" or a == "quit":
        print("Good bye have a nice day")
        break 

    else:
        print("Sorry i dont understand")
