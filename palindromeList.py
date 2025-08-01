#Stephanie Heimbrecht, 7-14-25
#Lab #7 - sees if the list is a palindrome

def listInput():
    inputList=[]
    i=0
    while(True):
        user=input("Input an element of your list: ")
        if user=='*':
            break
        else:
            inputList.append(user)
        i+=1
    return inputList

def palindromeList(list):
    for i in range(len(list)//2):
        if list[i]!=list[len(list)-i-1]:
            return False
    return True

def main():
    input=listInput()
    answer=palindromeList(input)
    print("The list is a palindrome:", answer)

if __name__=='__main__':
    main()