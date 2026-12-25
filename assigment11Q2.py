def countno(no):
    count = 0

    while no > 0:
        count = count + 1
        no = no // 10

    return count    

def main():
    no = int(input("enter a number"))
    print(countno(no)) 

if __name__ == "__main__":
    main()
