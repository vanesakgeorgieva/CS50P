deposit = 0

while deposit < 50:
    print(f"Amount due: {50 - deposit}")
    coin = int(input("Insert coin: "))
    if coin == 5 or coin == 10 or coin == 25:
        deposit += coin
        if deposit >= 50:
            print(f"Change Owed: {deposit - 50}")
            break
    else:
        continue