userMark = int(input("Enter your Mark: "))

if userMark < 50:
    print("fail")
elif userMark >= 50 and userMark < 60:
    print("Grade D")
elif userMark >= 60 and userMark < 70:
    print("Grade C")
elif userMark >= 70 and userMark < 80:
    print("Grade B")
elif userMark >= 80 and userMark <= 100:
    print("Grade A")