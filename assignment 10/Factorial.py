def Factorial(No):
    Ans = 1
    for i in range(1, No + 1):
        Ans = Ans * i

    print(Ans)


def main():
    Factorial(5)


if __name__ == "__main__":
    main()