def factorial(no):
    ans = 1
    for i in range(1, no + 1):
        ans = ans * i
    return ans 

def main():
    no = int(input("enter the no:"))
    print(factorial(no))

if __name__ == "__main__":
    main()
