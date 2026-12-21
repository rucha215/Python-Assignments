def chkdivisible():
    no = int(input("enter a number"))

    if (no % 3 == 0) and (no % 5 ==0):
        print("divisible by 3 and 5")
    else:
        print("not divisible")

chkdivisible()
    