def format_input(user_input):
    formatted_input = user_input.strip().lower()
    match formatted_input:
        case "42" | "forty two" | "forty-two":
            return True
        case _:
            return False

def main():
    user_input = input("What is the Answer to the Great Question of Life, the Universe and Everything? ")
    check_input = format_input(user_input)
    if (check_input):
        print("Yes")
    else:
        print("No")

main()