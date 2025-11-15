import random
# g
computer = random.choice([-1,0,1])
youstr=input("enter your choice:")
youdict ={"s":1,"w":-1,"g":0}
reverseDict ={1:"snake",-1:"water",0:"gun"}

you =youdict[youstr]
print(f"you chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer==you):
    print('its a draw')
else:
    if(computer==-1 and you==1):
        print("you win!")    
    elif(computer==-1 and you==0):
        print("you Lose!")
    elif(computer==1 and you==-1):
        print("you Lose!")
    elif(computer==1 and you==0):
        print("you Win!")
    elif(computer==0 and you==-1):
        print("you Win!")
    elif(computer==0 and you==1):
        print("you Lose!")
    
    else:
        print("Somthing went wrong!")





