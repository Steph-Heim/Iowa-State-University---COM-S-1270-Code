#Stephanie Heimbrecht, 7-9-25
#Lab 6 -to see if you can read a word front to back (palindrome)
import reverseString
def palindromeCheckV1(s1):
    news=reverseString.reverseStringV1(s1)
    if (news == s1):
        return "is"
    else:
        return "is not"
def palindromeCheckV2(s2):
    length=len(s2)
    for i in range(length//2):
        if s2[i]!=s2[length-1-i]:
            return "is not"
        else:
            return "is"
def main():
    s1=str(input("String: "))
    ans1=palindromeCheckV1(s1)
    print("For the first version: ", s1, ans1, "a palindrome")
    s2=str(input("String: "))
    ans2=palindromeCheckV2(s2)
    print("For the second version: ", s2, ans2, "a palindrome")
    
if __name__=='__main__':
    main()