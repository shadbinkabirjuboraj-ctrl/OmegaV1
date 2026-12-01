with open('../wordsample.txt', 'r') as f:
    dataset = f.read()

print(f"The converted lower case sentence:\n{dataset.lower()}\n")

wordList = dataset.split()
print(f"The list of words in the sentence:\n{wordList}\n")

print(f"Total number of words: {len(wordList)}\n ")

wordDict = {}
for x in wordList:
    totalNumber = wordList.count(x)
    wordDict[x] = totalNumber

sorted_dict = sorted(wordDict.items(),
                     key=lambda x: x[1],
                     reverse=True)
top_five = sorted_dict[:5]
print(f"the top 5 words are:\n")
for x,y in top_five:
    print(f"{x}: {y}")