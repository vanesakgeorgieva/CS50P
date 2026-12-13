def camel_to_snake(camel_case):
    snake_case = ""
    for letter in camel_case:
        if letter.isupper():
            snake_case += "_" + letter.lower()
        else:
            snake_case += letter

    print(snake_case)


def main():
    camel_case = input("Write name: ")
    camel_to_snake(camel_case)


main()