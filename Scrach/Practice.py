def myFunction(x,y):
    return x + y
def myFunction2(z):
    if z < 0:
        return "Negative"
    elif z > 0:
        return "Positive"
    else:
        return "Zero"

x, y = int(input("Enter 1st number: ")), int(input("Enter 1st number: "))
result = myFunction(x, y)
print(result)
print(myFunction2(result))