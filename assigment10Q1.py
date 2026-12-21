def table(no):
    for i in range(1,11):
        print(no, "*" ,i ,"=", no*i)

def main():
    no = int(input("enter the no:")) 
    table(no)

if __name__ == "__main__":
    main()

