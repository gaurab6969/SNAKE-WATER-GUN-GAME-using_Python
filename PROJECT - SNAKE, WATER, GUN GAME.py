#SNAKE, WATER, GUN GAME
'''
1 = SNAKE = s
-1 = WATER = w
0 = GUN = g

'''
import random
print("\nSNAKE - WATER - GUN \n")

computer = random.choice([-1,0,1])
u = input("Enter your choice: ")
urDict = {"s":1, "w":-1, "g":0}
reverseDict={1:"SNAKE", -1:"WATER", 0:"GUN"}

you = urDict[u]
print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer == you):
    print("It's a DRAW!!!")
else:
    if((computer-you) == -1 or (computer-you) == 2):
        print("oops, You LOSE!!!")
    else:
        print("Congrat's, You WIN!!!")

        
# if(computer == you):
#     print("It's a DRAW!!!")
# else:
#     if(computer==1 and you==-1): #2
#        print("Oops, You LOSE!!!")    
    
#     elif(computer==-1 and you==0): #-1
#        print("Oops, You LOSE!!!")

#     elif(computer==0 and you==1): #-1
#         print("Oops, You LOSE!!!")

#     elif(computer==-1 and you==1): #-2
#         print("Congrat's, You WIN!!!")

#     elif(computer==0 and you==-1): #1
#         print("Congrat's, You WIN!!!")

#     elif(computer==1 and you==0): #1
#         print("Congrat's, You WIN!!!")
#     else:
#         print("Something went wrong")

