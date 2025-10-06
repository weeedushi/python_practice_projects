''' 
Workflow of the project:
1- input from user(rock, paper scissor)
2- computer choice randomly not conditionally
3- print the result

'''

import random

item_list= ["rock", "paper", "scissor"]

user_choice = input("Enter your choice=> ROCK, PAPER OR SCISSOR \n")
user_choice=user_choice.lower()
comp_choice = random.choice(item_list)

print(f"User choice = {user_choice} \nComputer choice = {comp_choice}")


# if user enters invalid input
if(user_choice not in item_list):
    print("invalid input")

#condition of draw
elif(user_choice==comp_choice):
    print("DRAW")

elif(user_choice=="rock"):
    if(comp_choice=="scissor"):
        print("USER WINS")
    else:
        print("COMPUTER WINS")

elif(user_choice=="scissor"):
    if(comp_choice=="paper"):
        print("USER WINS")
    else:
        print("COMPUTER WINS")

elif(user_choice=="paper"):
    if(comp_choice=="rock"):
        print("USER WINS")
    else:
        print("COMPUTER WINS")
