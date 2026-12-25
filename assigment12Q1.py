def Check(Char):
    if Char in "aeiouAEIOU":
        return "Vowel"
    else:
        return "Consonant"

def main():
    Char = input("Enter character: ")
    print(Check(Char))

if __name__ == "__main__":
    main()