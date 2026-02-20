import random

def get_choice():
    options = ["rock", "paper", "scissors"]
    user_c = input("Enter one of the following (rock, paper, scissors) : ")
    computer_c = random.choice(options)
    choice = {"computer": computer_c, "user": user_c}
    return choice

def check_win(computer,user):
    print(f"You chose {user} ")