Even = lambda No: No % 2 == 0

def main():
    Data = [1, 2, 3, 4, 5, 6, 8]

    FData = list(filter(Even, Data))

    print("Even numbers:", FData)
    print("Count of even numbers:", len(FData))

if __name__ == "__main__":
    main()