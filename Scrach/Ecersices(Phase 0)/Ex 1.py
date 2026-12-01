userDict = {}

userName = input("Enter your name: ")
userTopic = input("Enter your topic: ")
userLevel = input("Enter your level: ")

userDict["userName"] = userName
userDict["userTopic"] = userTopic
userDict["userLevel"] = userLevel

print(f'My name is {userDict['userName']}.\n'
      f'I want to learn about {userDict['userTopic']}.\n'
      f'and Explain this topic at a level {userDict['userLevel']}\n'
      f'Use simple examples and explain step by step.')
i = 1
for x,y in userDict.items():
    print(f'{i}. {x}: {y}')
    i = i + 1