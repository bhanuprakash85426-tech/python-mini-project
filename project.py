import random

target = random.randint(1,100)
while True:
    userchoice = input("Guess the target or Quit(Q):")
    if (userchoice == "Q"):
        break
    userchoice = int(userchoice)
    if (userchoice == target):
        print("Success and Correct guess!!")
        break
    elif (userchoice < target):
        print("Take a bigger guess:")
    else:
        print("take a smaller guess") 
print("GAME OVER....")