from time import sleep

def getint(question, min, max):
    while True:
        try:
            a = int(input(question))
            if (max == None and min == None):
                pass
            elif (max > a > min):
                pass
            else:
                print (f"Please enter a number between {min} and {max}")
                continue
            return a
        except ValueError as e:
            print (f"{e}\nPlease enter a whole number")

def get(question, a, b):
    while True:
        y = input(question)
        x = [a, b]
        if y not in x:
            print (f"Please enter '{x[1]}' or '{x[2]}': ")
            continue
        else:
            pass
        return y

def da_thing():
    sleep(1)
    print ("...")
    sleep(1)

num1 = getint("Please enter the first number: ", None, None)
num2 = getint("Please enter the second number: ", None, None)
num3 = getint("Please enter the third number: ", None, None)
is_correct = get("Please enter \'YES\' or \'NO\': ", "YES", "NO")
if (is_correct == 'YES'):
    a = getint("What number should num1 be", 1, 3)
    if (a == 2):
        num1 = num2
    
    else:
        num1 = num3
    b = getint("What number should num2 be", 1, 3)
    if (b == 3):
        num2 == num3
    elif (b == 2):
        pass
    else:
        num2 == num1
    c = getint("What number should num3 be: ", 1, 3)
    if (c == 1):
        num3 = num1
    elif (c == 2):
        num3 = num2
    else:
        pass
else:
    pass

added = num1+num2+num3
print (added)