def prime(no):
    if no <= 1:
        return False
    
    for i in range(2,no):
       if (no % i == 0):
           return False

    return True   
        

def main():
    no = int(input("enter the number"))

    if prime(no):
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()


       

