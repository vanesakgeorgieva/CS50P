def calculate(user_input):
    x, y, z = user_input.lower().strip().split(" ")

    match y:
        case "+":
            print(f"{float(x) + float(z):.1f}")
        case "-":
            print(f"{float(x) - float(z):.1f}")
        case "*":
            print(f"{float(x) * float(z):.1f}")
        case "/":
            print(f"{float(x) / float(z):.1f}")

def main():
    user_input = input("Expression: ")
    calculate(user_input)

main()