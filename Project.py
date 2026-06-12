import random
computer = random.choice([-1,0,1])
youtsr = input("Enter your choice:")
youDict = {"s":1,"w":0,"g":-1}
reverseDict ={1:"Snake",0:"Water",-1:"Gun"}
you = youDict[youtsr]

print(f"You choose:{reverseDict[you]}\ncomputer choose:{reverseDict[computer]}")
if(computer==you):
    print("Its draw")
else:    
 if(computer==1 and you==0):
    print("You lose!")
 elif(computer==1 and you==-1):
    print("You win")    
 elif(computer==0 and you==1):
    print("You win")  
 elif(computer==0 and you==-1):
    print("You lose!")   
 elif(computer==-1 and you==1):
    print("You lose!")  
 elif(computer==-1 and you==0):
     print("You win") 
 else:
    print("Something went wrong")    