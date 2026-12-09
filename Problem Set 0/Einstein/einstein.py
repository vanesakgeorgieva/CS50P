def main():
    mass = int(input("m: "))
    energy = calculate(mass)
    print(f"E: {energy}")

def calculate(mass):
    energy = mass * (300000000*300000000)
    return energy


main()