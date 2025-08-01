#Stephanie Heimbrecht, 7-9-25
#Lab 6 - reverses string order, printing out the opposite order than the orginal

def reverseStringV1(s1):
    return s1[::-1]
def reverseStringV2(s2):
    return ''.join(reversed(s2))
def reverseStringV3(s3):
    news=''
    for i in range(len(s3)-1, -1,-1):
        news+=s3[i]
    return news
def reverseStringV4(s4):
    news=''
    for i in s4:
        news= i+news
    return news
def reverseStringV5(s5):
    news=''
    i=len(s5)-1
    while (len(news)!=len(s5)):
        news+=s5[i]
        i-=1
    return news
def main():
    s1=str(input("String for first version: "))
    ans1=reverseStringV1(s1)
    print("For version 1: ", s1, "goes to ", ans1)
    s2=str(input("String for second version:"))
    ans2=reverseStringV2(s2)
    print("For version 2: ", s2, "goes to ", ans2)
    s3=str(input("String for third version:"))
    ans3=reverseStringV3(s3)
    print("For version 3: ", s3, "goes to ", ans3)
    s4=str(input("String for fourth version:"))
    ans4=reverseStringV4(s4)
    print("For version 4: ", s4, "goes to ", ans4)
    s5=str(input("String for fifth version:"))
    ans5=reverseStringV5(s5)
    print("For version 5: ", s5, "goes to ", ans5)
    
if __name__=='__main__':
    main()