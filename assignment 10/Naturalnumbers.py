def Sum(No):
    Ans = 0

    for i in range(1, No + 1):
        Ans = Ans + i

    print(Ans)


def main():
    Sum(5)


if __name__ == "__main__":
    main()