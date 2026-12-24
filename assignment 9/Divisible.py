def Checkdivision(No):
    if(No%3==0)and(No%5==0):
        print("divisible by 3 and 5")

    else:
        print("not didvisble by 3 and 5")
    
def main():
    Checkdivision(15)

if __name__=="__main__":
    main()