def main():
    user_input = input("What time is it? ")
    time = convert(user_input)

    if 7.0 <= time <= 8.0:
        print("breakfast time")
    elif 12.0 <= time <= 13.0:
        print("lunch time")
    elif 18.0 <= time <= 19.0:
        print("dinner time")


def convert(time):
    hours, minutes = time.strip().lower().split(":")
    return float(hours) + float(minutes) / 60



if __name__ == "__main__":
    main()