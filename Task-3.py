"""
Basic Rule-Based Chatbot
-----------------------------------
This chatbot responds to simple user inputs using predefined rules.
- Uses conditional statements (if-elif)
- Runs in a loop until user exits
"""

def chatbot():
    # Initial greeting message
    print("Chatbot is running! Type 'bye' to exit.")

    # Infinite loop to keep chatbot running
    while True:
        # Take user input and convert to lowercase for consistency
        user_input = input("You: ").lower()

        # Check different user inputs and respond accordingly
        if user_input == "hello":
            print("Bot: Hello!  How can I help you?")
        
        elif user_input == "how are you":
            print("Bot: I'm doing great! Thanks for asking")
        
        elif user_input == "what is your name":
            print("Bot: I am a simple Python chatbot")
        
        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day")
            break  # Exit the loop
        
        else:
            # Default response for unknown input
            print("Bot: Sorry, I didn't understand that.")

# Call the chatbot function to start interaction
chatbot()
