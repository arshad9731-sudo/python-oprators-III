def ascii_checker():
    print("=========================================")
    print("      ASCII VALUE CHECKER & DECODER      ")
    print("=========================================")
    print("Type your text to reveal its secret numeric codes.")
    print("Type 'exit' to close the program.\n")

    while True:
        user_input = input("Enter character(s), digit, or symbol: ")

        # Check if the user wants to quit
        if user_input.lower() == "exit":
            print("Goodbye! Happy coding.")
            break

        # Handle empty input
        if not user_input:
            print("You didn't type anything. Try again!\n")
            continue

        print("\n--- Secret ASCII Codes ---")
        
        # Loop through each character in the input string
        for char in user_input:
            # ord() converts a character to its numeric ASCII/Unicode value
            ascii_code = ord(char)
            
            # Formatting the output for readability
            # Displays spaces visibly as [Space]
            display_char = "[Space]" if char == " " else char
            print(f"Character: {display_char:<8} -> Secret Code: {ascii_code}")
            
        print("-" * 26 + "\n")


if __name__ == "__main__":
    ascii_checker()

