ROWS = ("qwertyuiop", "asdfghjkl", "zxcvbnm")


def transform(text, action):
    shift = 1 if action == "e" else -1
    result = []

    for char in text:
        for row in ROWS:
            if char in row:
                index = row.index(char)
                result.append(row[(index + shift) % len(row)])
                break
        else:
            result.append(char)

    return "".join(result)


if __name__ == "__main__":
    action = input("Enter action (e/d): ")
    while action not in ("e", "d"):
        action = input("Enter action (e/d): ")

    text = input("Enter text: ")
    print(transform(text, action))
