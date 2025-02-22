from random import randint
# List that contains the choices for the Magic 8 Ball
responses = ["Yes", "No", "Probably", "Maybe", "I don't think so", "Perhaps",
             "It's possible", "Yes, I think so"]

print("Welcome to the Magic 8 ball!")
# While loop
while True:
    question = input("Ask me a question: ")
    print(responses[randint(0, 7)])

    while True:
        play = input("Would you like to play again? (Y/N) ").lower()   # Makes whatever the user types to lower case.
        print ("")

        if play == "y":
            continue

        elif play == "n":
            print("Goodbye!")
            break

        else:
            print("I didn't quite catch that.")

    break
