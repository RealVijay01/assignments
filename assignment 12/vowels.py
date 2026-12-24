def CheckVowel(char):
    if char in( ('a', 'e', 'i', 'o', 'u')):
        return True
    
    else:
        return False

def main():
    char=input("Enter the character:")
    if CheckVowel (char.lower()):
        print("Vowel")

    else:
        print("Consonant")


    

if __name__=="__main__":
    main()
