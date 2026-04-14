"""
WORKFLOW OF PROJECT:
1- Input from user(Rock,paper,scissor)
2- Computer choice(Computer will choose randomly not conditionally)
3- Result print

Cases:
A- rock
Rock - Rock = Tie
Rock - Paper = Paper win
Rock - Scissor = Rock win

B- Paper
Paper - Paper = Tie
Paper - Rock = Paper win
Paper - Scissor = Scissor win

C- Scissor
Scissor - Scissor = Tie
Scissor - Paper = Scissor win
Scissor - Rock = Rock win

"""
import random
item_list = ["Rock", "Paper", "Scissor"]

user_choice = input("Enter your choice = Rock, Paper, Scissor= ")
comp_choice = random.choice(item_list)

print(f"user choice = {user_choice}, computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("Both chooses same = Match Tie")
elif user_choice == "Rock":
    if comp_choice == "paper":
        print("Paper covers Rock = computer win")
    else:
        print("Rock smashes Scissor = you win")
elif user_choice == "Paper":
    if comp_choice == "Scissor":
        print("Scissor cuts paper = computer win")
    else:
        print("Paper covers Rock  = you win")
elif user_choice == "Scissor":
    if comp_choice == "Paper":
        print("Scissor cuts paper = you win")
    else:
        print("Rock smashes Scissor = Computer win")
        
        
