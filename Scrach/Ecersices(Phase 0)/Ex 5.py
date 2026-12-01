def valid_number():
    while True:
        try:
            usernumber = int(input("Enter a number: "))
            print(f"Your number is {usernumber}")
            break
        except ValueError:
            print('Invalid input!!')
valid_number()