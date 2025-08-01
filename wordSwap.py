#Stephanie Heimbrecht, 7-16-25
#Lab #8 - 
import random
def wordSwap(userin):
    words=userin.split()
    unique=list(set(words))#unique words
    possible=list(words)
    worddiction= {}
    for key in unique:
        worddiction[key]=random.choice(possible)
    print("Word Swap:\n", worddiction)
    diction2=[]
    for origin in words:
        diction2.append(worddiction.get(origin, origin))
    print("New Sentence: ")
    print("".join(diction2))
    
def main():
    userin=str(input("Enter a Sentence: "))
    wordSwap(userin)
    

if __name__=="__main__":
    main()