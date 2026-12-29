Divisible = lambda No: No % 5 == 0

def main():
    No = int(input("Enter number: "))

    Ans = Divisible(No)

    print(Ans)

if __name__ == "__main__":
    main()