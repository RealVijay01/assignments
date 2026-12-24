def DisplayEven(No):
    for i in range(1, No + 1):
        if i % 2 == 0:
            print(i)


def main():
    DisplayEven(10)


if __name__ == "__main__":
    main()