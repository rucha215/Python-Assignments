def Reverse(No):
    Ans = 0

    while No > 0:
        Digit = No % 10
        Ans = Ans * 10 + Digit
        No = No // 10

    return Ans

def main():
    No = int(input("Enter number: "))
    print(Reverse(No))

if __name__ == "__main__":
    main()