def Area(Radius):
    Ans = 3.14 * Radius * Radius
    return Ans

def main():
    Radius = float(input("Enter radius: "))

    print("Area of Circle:", Area(Radius))

if __name__ == "__main__":
    main()