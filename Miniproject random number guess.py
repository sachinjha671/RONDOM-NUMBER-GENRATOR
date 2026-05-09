import random

target= random.randint(1,100)
while True:
    userchoice= int(input("Guess the target or Quit(Q)"))
    if(userchoice== "Q"):
        break
    userchoice =int (userchoice)
    if (userchoice== target):               
        print("Sucess : Correct Guess!!")
        break
    elif(userchoice < target):
        print("Your number was to small .Take a bigger gussee...")
    else:
        print("Your number was to big.Take a smaller guess...")

 

print ("----- Game is over -----")