def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    first_digit = 0
    if 2 <= len(s) <= 6:
        if not s.isalnum():
            return False
        if s[0:2].isalpha():
            for char in s:
                if char.isdigit():
                    first_digit += 1
                    if first_digit == 1 and char == "0":
                        return False
                elif first_digit >= 1:
                    return False
            return True
    return False


main()