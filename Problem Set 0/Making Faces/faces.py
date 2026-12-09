def main():
    user_input = input()
    emoji_input = convert(user_input)
    print(emoji_input)

def convert(emoticon_input):
    emoticon_input = emoticon_input.replace(":)", "🙂")
    emoticon_input = emoticon_input.replace(":(", "🙁")
    return emoticon_input


main()