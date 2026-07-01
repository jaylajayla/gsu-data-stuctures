def browser_simulation(commands):
    back_stack = []
    forward_stack = []
    current_page = "http://www.google.com/"

    for command in commands:
        if command.startswith("VISIT"):
            parts = command.split()
            if len(parts) < 2:
                print("Ignored")
                continue
            url = parts[1]
            back_stack.append(current_page)
            current_page = url
            forward_stack = []
            print(current_page)

        elif command == "BACK":
            if back_stack:
                forward_stack.append(current_page)
                current_page = back_stack.pop()
                print(current_page)
            else:
                print("Ignored")

        elif command == "FORWARD":
            if forward_stack:
                back_stack.append(current_page)
                current_page = forward_stack.pop()
                print(current_page)
            else:
                print("Ignored")

        elif command == "QUIT":
            break
        else:
            print("Ignored")  


if __name__ == "__main__":
    commands = [
        "VISIT http://www.gmail.com/",
        "VISIT http://www.facebook.com/",
        "BACK",
        "BACK",
        "BACK",
        "FORWARD",
        "VISIT http://acm.sgu.ru/",
        "BACK",
        "BACK",
        "FORWARD",
        "FORWARD",
        "FORWARD",
        "QUIT"
    ]
    browser_simulation(commands)
