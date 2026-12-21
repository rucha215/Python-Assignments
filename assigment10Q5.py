def even(no):
    for i in range(1,no + 1, 2):
        print(i)
    

def main():
    no = int(input("enter a no"))
    even(no)

if __name__ == "__main__":
    main()    
