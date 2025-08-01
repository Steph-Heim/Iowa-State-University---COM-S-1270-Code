#Stephanie Heimbrecht, 7-15-25
#Lab #8 - allows you to select a book and analyze it

def analyzeBook(title):
    filename=title+'.txt'
    count = {}
    with open(filename, 'r') as f:
        for line in f:
            for word in line.split():# remove punctuation
                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')
# ignore case
                word = word.lower()
# ignore numbers
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
        keys = list(count.keys())
        keys.sort()
    return count
# save the word count analysis to a file
    title2=title+'_words.txt'
    with open(title2, 'w') as out:
        for word in keys:
            out.write(word + " " + str(count[word]))
            out.write('\n')
    
def outputAnalysis(counts,title):
    #sort
    sortedkeys=sorted(counts.keys())
    #output into new text file
    newname=f"{title}_analysis.txt"
    with open(newname, 'w') as f:
        for keys in sortedkeys:
            f.write(f"{keys}: {counts[keys]}\n")
def main():
    title=str(input("Please Enter Your Title: "))
    countDict=analyzeBook(title)
    outputAnalysis(countDict, title)
    print("Analysis Complete!")

if __name__=="__main__":
    main()