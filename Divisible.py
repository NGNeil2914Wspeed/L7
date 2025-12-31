
def getint(question):
    while True:
        try:
            a = int(input(question))
            return a
        except BaseException as e:
            print (f"{e}\nPlease enter a whole number")

def main():
   numerator = getint("Please enter the numerator")
   denominator = getint("Please enter the denominator")

   a = numerator%denominator
   if a != 0:
    s = "not"
   else:
      s = ("")
   print (f"{numerator} is {s} divisible")

if __name__ == "__main__":
   main()
else:
   pass