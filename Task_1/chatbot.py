# ==============================================================================
# Task 1: Simple Rule-Based Chatbot in Python
# ==============================================================================
# File: chatbot.py
# Description: A beginner-friendly rule-based chatbot built with simple Python
# control flow structures (functions, loops, string cleaning, and if-elif-else).
# ==============================================================================

def chatbot():
    """
    Main function to run the interactive rule-based chatbot loop.
    """
    # Print a decorative visual header line
    print("=" * 65)
    # Display welcoming header text to the user
    print("  Welcome to PyBot! Your simple rule-based AI assistant.")
    # Explain how to exit the chatbot application
    print("  Type 'bye', 'exit', or 'quit' to end the conversation.")
    # Print closing decorative visual line
    print("=" * 65)

    # Start an infinite loop to continuously receive user inputs
    while True:
        # Prompt the user for input and process the text:
        # - input("\nYou: ") displays prompt and captures raw user string input
        # - .lower() converts text to lowercase so matching is case-insensitive
        # - .strip() removes accidental leading and trailing whitespace
        user_input = input("\nYou: ").lower().strip()

        # ----------------------------------------------------------------------
        # Rule 1: Handle empty inputs (e.g., user just pressed Enter)
        # ----------------------------------------------------------------------
        if user_input == "":
            # Warn the user that empty string cannot be processed
            print("PyBot: Please type something so I can respond!")
            # 'continue' skips the remaining loop body and starts back at the top
            continue

        # ----------------------------------------------------------------------
        # Rule 2: Special Easter Egg Trigger ('fly' or 'antigravity')
        # ----------------------------------------------------------------------
        # Check if the user typed the secret keyword 'fly' or 'antigravity'
        elif "fly" in user_input or "antigravity" in user_input:
            # Print an easter egg message before opening Python's comic
            print("PyBot: Woah! Accessing secret antigravity mode... Flying away! 🚀")
            # Import Python's built-in antigravity module (triggers xkcd comic in web browser)
            import antigravity

        # ----------------------------------------------------------------------
        # Rule 3: Exit / Terminate Session Condition
        # ----------------------------------------------------------------------
        # Check if the user input matches any of the termination commands
        elif user_input in ["bye", "exit", "quit", "goodbye"]:
            # Print a polite goodbye message
            print("PyBot: Goodbye! Have a fantastic day!")
            # 'break' stops the while loop immediately to end execution
            break

        # ----------------------------------------------------------------------
        # Rule 4: Basic Greetings
        # ----------------------------------------------------------------------
        # Check if the user message contains common greeting keywords
        elif "hello" in user_input or "hi" in user_input or "hey" in user_input or "greetings" in user_input:
            # Respond with a standard greeting message
            print("PyBot: Hello there! How can I help you today?")

        # ----------------------------------------------------------------------
        # Rule 5: Question - "What is your name?"
        # ----------------------------------------------------------------------
        # Check if the user is asking about the chatbot's identity
        elif "name" in user_input:
            # Share the chatbot's name and nature
            print("PyBot: My name is PyBot! I'm a simple rule-based chatbot built with Python.")

        # ----------------------------------------------------------------------
        # Rule 6: Question - "What can you do?" / Capabilities / Help
        # ----------------------------------------------------------------------
        # Check if user is asking what capabilities the bot has
        elif "what can you do" in user_input or "help" in user_input or "capabilities" in user_input:
            # Describe available functionality
            print("PyBot: I can chat with you, tell you my name, answer simple questions, or even trigger a secret easter egg if you type 'fly'!")

        # ----------------------------------------------------------------------
        # Rule 7: Question - "How are you?"
        # ----------------------------------------------------------------------
        # Check if user asks about status/feeling
        elif "how are you" in user_input or "how do you do" in user_input:
            # Respond with a cheerful status message
            print("PyBot: I'm just a python script, but I'm running smoothly! Thanks for asking!")

        # ----------------------------------------------------------------------
        # Rule 8: Question - "Who created you?"
        # ----------------------------------------------------------------------
        # Check if user asks about author/creation
        elif "who created you" in user_input or "who made you" in user_input:
            # Attribute creation to Python logic
            print("PyBot: I was created using beginner-friendly Python if-else statements!")

        # ----------------------------------------------------------------------
        # Rule 9: Default Fallback Response
        # ----------------------------------------------------------------------
        # 'else' executes if none of the above conditions evaluated to True
        else:
            # Inform the user that the input was not understood
            print("PyBot: I'm sorry, I didn't quite understand that. Try asking 'What is your name?' or 'What can you do?'")


# Standard Python entry point check
if __name__ == "__main__":
    # Call the chatbot function to run the application
    chatbot()
