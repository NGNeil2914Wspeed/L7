def getint(question):
    while True:
        try:
            a = int(input(question))
            return a
        except ValueError as e:
            print (f"{e}\nPlease enter a whole number")
a = getint("Please enter  number: ")
b = getint("Please enter  number: ")
c = getint("Please enter  number: ")
d = getint("Please enter  number: ")
average = b**c+d/b*c+a
print (f"average score: {average}")