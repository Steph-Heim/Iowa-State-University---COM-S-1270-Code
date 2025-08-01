#Stephanie Heimbrecht, 7-14-25
#Lab #7 - finds max and min of a list

def listInput():
    inputList=[]
    i=0
    while(True):
        user=input("Input an element of your list: ")
        if user=='*':
            break
        else:
            inputList.append(int(user))
        i+=1
    return inputList

def findMin(list):
    min=list[0]
    for i in range(len(list)):
        if list[i]<min:
            min=list[i]
    return min
def findMax(list):
    max=list[0]
    for i in range(len(list)):
        if list[i]>max:
            max=list[i]
    return max
def main():
    inputList=listInput()
    answer=findMin(inputList)
    answer2=findMax(inputList)
    print("The min is:", answer, "and the max is:", answer2)

if __name__=='__main__':
    main()