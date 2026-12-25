def CheckPalindrome(No):
    Temp = No
    Ans = 0

    while No > 0:
        Digit = No % 10
        Ans = Ans * 10 + Digit
        No = No // 10

    return Temp == Ans

def main():
    No = int(input("Enter number: "))

    if CheckPalindrome(No):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()