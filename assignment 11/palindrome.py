def CheckPalindrome(No):
    Temp = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Temp == Rev


def main():
    No = int(input("Enter a number: "))

    if CheckPalindrome(No):
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()