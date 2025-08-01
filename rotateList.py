#Stephanie Heimbrecht, 7-14-25
#Lab #7 - takes inputted list and adjusts the list by the "rot" value

def listInput():
    inputList=[]
    while(True):
        user=input("Input an element of your list: ")
        if user=='*':
            break
        else:
            inputList.append(int(user))
    return inputList

def rotateList(list0, rot):
    newlist=[]*len(list0)
    used= rot%len(list0)
    newlist= list0[-used:] +list0[:-used]
    return newlist

def main():
    input1=listInput()
    rot=int(input("Rotating number: "))
    answer=rotateList(input1, rot)
    print('Original: {0}, num = {1} => {2}'.format(input1,rot,answer))

if __name__=='__main__':
    main()