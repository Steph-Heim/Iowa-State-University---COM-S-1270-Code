#Stephanie Heimbrecht, 7-3-25
#Lab 5 - this code creates a multiplication table, with size specified by user

def multiplicationTable(lowNum, highNum):
    for i in range(lowNum, highNum+1):
        for j in range(lowNum, highNum+1):
            print(repr(i*j).rjust(4), end="")
        print('')

def main():
    lowNum=int(input("Low number: "))
    highNum=int(input("High number: "))
    multiplicationTable(lowNum, highNum)

if __name__=="__main__":
    main()