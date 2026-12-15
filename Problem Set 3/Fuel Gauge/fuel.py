def main():
    percentage = round(get_fraction() * 100)
    if percentage <= 1:
        print("E")
    elif percentage >= 99:
        print("F")
    else:
        print(f"{percentage}%")



def get_fraction():
    while True:
        try:
            x, y = input("Fraction: ").split("/")
            x = int(x)
            y = int(y)
            if 0 <= x <= y:
                return x / y
        except (ValueError, ZeroDivisionError):
            pass

main()