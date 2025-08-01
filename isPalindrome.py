#Stephanie Heimbrecht, 8-1-25
#Lab 11 - determines if a word is a palindrome through two functions
def isPalindromeIterative(word):
    word=word.lower()
    left, right= 0, len(word)-1
    while left<right:
        if word[left]!=word[right]:
            return False
        left +=1
        right -=1
    return True
def isPlaindromeRecursive(word):
    word=word.lower()
    if len(word)<=1:
        return True
    if word[0]!=word[-1]:
        return False
    return isPlaindromeRecursive(word[1:-1])
def main():
    word=str(input("Word:"))
    print("Iterative result: ", isPalindromeIterative(word))
    print("Recursive result: ", isPlaindromeRecursive(word))

if __name__=="__main__":
    main()