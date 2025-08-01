#Stephanie Heimbrecht, 7-14-25
#Lab #7 - shows user the inputted list and has the value 'num' at the end of the new list

def listInput():
    inputList=[]
    while(True):
        user=input("Input an element of your list: ")
        if user=='*':
            break
        else:
            inputList.append(int(user))
    return inputList

def endNum(num, list1):
    frontlist=[]
    backlist=[]
    for i in list1:
        if i==num:
            backlist.append(i)
        else:
            frontlist.append(i)
    fulllist= frontlist + backlist
    return fulllist

def main():
    list0=listInput()
    num=int(input("What number at the end: "))
    answer=endNum(num, list0)
    print('Original: {0}, num = {1} => {2}'.format(list0,num,answer))
if __name__=='__main__':
    main()