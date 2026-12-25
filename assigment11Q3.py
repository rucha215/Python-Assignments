def sum(no):
    count = 0

    while no > 0:
        digit = no % 10
        count = count + digit
        no = no // 10
        

    return count    

def main():
    no = int(input("enter a number"))
    print(sum(no)) 

if __name__ == "__main__":
    main()
