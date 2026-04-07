'''Task 1 :Snake, water and gun id variation of the children's game "rock-paper-scissors" where players use hand geusters to reperesents a snake, 
 water or a gun. the gun beats the snake, the water beats the gun, and the snake beats the water. write a python program to 
 create a snake water gun game in python using if-else statements. do not create any fancy gui. user proper functions to check for win'''

import random 

def get_computer():
    choices = ["snake", "water", "gun"]
    return random.choice(choices)
def check_winner(user, computer):
    if user == computer:
        return "Draw" 
    
    if user == "gun" and computer == "snake":
        return "User Wins"
    elif user == "water" and computer == "gun":
        return "User Wins"
    elif user == "snake" and computer == "water":
        return "User Wins"
    else:
        return "Computer Wins" 
    
def play_game():
    print("Welcome to Snake-Water-Gun Game!")
    print("Choices : snake, water, gun") 
    
    user_choice = input("Enter your Choice: ").lower() 
    
    if user_choice not in ["snake", "water", "gun"]:
        print("Invalid choice! please try again.")
        return 
    
    computer_choice = get_computer() 
    print(f"\nuser choice:  {user_choice}")
    print(f"computer choice: {computer_choice}") 
    
    result = check_winner(user_choice, computer_choice)
    print(f"\nResult: {result}") 
    
play_game()