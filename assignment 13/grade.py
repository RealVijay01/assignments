def Binary(No):
    Bin = ""

    while No > 0:
        Digit = No % 2
        Bin = str(Digit) + Bin
        No = No // 2

    return Bin


def main():
    No = int(input("Enter a number: "))

    Ret = Binary(No)

    print("Binary equivalent:", Ret)


if __name__ == "__main__":
    main()