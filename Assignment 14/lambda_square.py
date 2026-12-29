Square = lambda No1, No2: No1 * No2

def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))

    Ans = Square(No1, No2)

    print("Multiplication is:", Ans)

if __name__ == "__main__":
    main()