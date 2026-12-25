def Area(No1, No2):
    Ans = No1 * No2
    return Ans

def main():
    Length = int(input("Enter length: "))
    Width = int(input("Enter width: "))

    print("Area of Rectangle:", Area(Length, Width))

if __name__ == "__main__":
    main()