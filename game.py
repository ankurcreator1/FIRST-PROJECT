import random
'''snake = 1
water = -1
gun = 0 '''

computer = random.choice([1,-1,0])
yourstr = input("enter your choice: ")
youDict = {"snake":1,"water":-1,"gun":0}
reverseDict = {1:"snake",-1:"water",0:"gun"}
you = youDict[yourstr]

#by now we have two numbers(variables)

print(f"you chose {reverseDict[you]}\end computer chose {reverseDict[computer]}")
if(computer==you):
    print("its a draw")
else:
    if(computer== -1 and you ==1):
        print("you win")
    elif(computer== -1 and you==0):
        print("you loose")
    elif(computer== 1 and you== -1):
        print("you loose")
    elif(computer== 1 and you==0):
        print("you win")
    elif(computer== 0 and you==-1):
        print("you win")
    elif(computer== 0 and you==1):
        print("you loose")
    else:
        print("something went wrong")