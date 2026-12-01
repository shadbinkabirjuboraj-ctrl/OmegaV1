with open('wordsample.txt', 'r') as f:
    dataset = f.read()

print(dataset)
print(dataset.count('Python'))
