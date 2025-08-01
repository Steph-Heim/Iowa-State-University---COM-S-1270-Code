#Stephanie Heimbrecht, 7-15-25
#Lab #8 - this removes the non-ascii characters in a .txt file

def filemagic(name):
    filenm=name + '.txt'
    f=open(filenm, 'r')
    content=f.read()
    return content

def removeNonASCII(fire):
    clean= ''
    for c in fire:
        j=ord(c)
        if j<128:
           clean+=c
    return clean
def updateName(old,new):
    name=old+'_clean.txt'
    f=open(name, 'w')
    f.write(new)
    return name

def main():
    old= str(input("Filename: "))
    fileact=filemagic(old)
    newfile=removeNonASCII(fileact)
    updateName(old, newfile)
if __name__=="__main__":
    main()