#Stephanie Heimbrecht, 7-9-25
#Lab 6 - this code returns the index of where the substring is. The substring is "is"
def findSubStringV1(s1):
    return s1.find("is")
def findSubStringV2(s2):
    if 'is' in s2:
        return s2.index('is')
    else:
        return 'nothing'
def findSubStringV3(s3):
    sub='is'
    for i in range(len(s3)-len(sub)+1):
        match=True
        for j in range(len(sub)):
            if s3[i+j]!=sub[j]:
                match=False
                break
        if match:
            return i
    return -1
def main():
    s1=str(input("1st string: "))
    ans1=findSubStringV1(s1)
    print("The index of 'is' is: ", ans1)
    s2=str(input("2nd string: "))
    ans2=findSubStringV2(s2)
    print("The index of 'is' is: ", ans2)
    s3=str(input("3rd string: "))
    ans3=findSubStringV3(s3)
    print("The index of 'is' is: ", ans3)
    
if __name__=='__main__':
    main()