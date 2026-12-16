months = [
"January",
"February",
"March",
"April",
"May",
"June",
"July",
"August",
"September",
"October",
"November",
"December"
]

while True:
    user_input = input("Date: ").strip()
    if any(char.isalpha() for char in user_input):
        try:
            month_day, year = user_input.split(",")
            month, day = month_day.split(" ")
            year = year.strip()
            day = int(day)
            if month in months and 1 <= day <= 31:
                print(f"{year}-{months.index(month)+1:02}-{day:02}")
                break
            else:
                continue
        except ValueError:
            pass
    else:
        try:
            month, day, year = user_input.split("/")
            month = int(month)
            day = int(day)
            year = int(year)
            if 1 <= day <= 31 and 1 <= month <= 12:
                print(f"{year}-{month:02}-{day:02}")
                break
            else:
                continue
        except ValueError:
            pass