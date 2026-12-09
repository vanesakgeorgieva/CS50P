def find_type(user_input):
    format_input = user_input.lower().strip().split(".")

    if len(format_input) < 2:
        print ("application/octet-stream")
    else:
        if len(format_input) > 2:
            format_input[1:] = format_input[-1:]
        match format_input[1]:
            case "gif":
                print ("image/gif")
            case "jpg":
                print ("image/jpeg")
            case "jpeg":
                print ("image/jpeg")
            case "png":
                print ("image/png")
            case "pdf":
                print ("application/pdf")
            case "txt":
                print ("text/plain")
            case "zip":
                print ("application/zip")
            case _:
                print ("application/octet-stream")

def main():
    user_input = input("File name: ")
    find_type(user_input)

main()