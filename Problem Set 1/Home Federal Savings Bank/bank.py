def format_greeting(user_input):
    formatted_greeting = user_input.lower().strip()
    if formatted_greeting[:5] == "hello":
        print ("$0")
    elif formatted_greeting[:1] == "h":
        print ("$20")
    else:
        print ("$100")

def main():
    user_input = input("Greeting: ")
    format_greeting(user_input)

main()