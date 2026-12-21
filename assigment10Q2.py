def number(no):
    ans = 0
    for i in range(no + 1):
        ans = ans + i
    return ans    
       
def main():
    no = int(input("enter the number:"))
    print(number(no))

if __name__ == "__main__":
    main()