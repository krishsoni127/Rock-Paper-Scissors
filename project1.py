
import random

computer = random.choice(["rock", "paper", "scissors"])

user = input("Enter rock, paper or scissors: ").lower()

print("Computer chose:", computer)

if user == computer:
    print("It's a Tie!")

elif user == "rock":
    if computer == "scissors":
        print("You Win!")
    else:
        print("Computer Wins!")

elif user == "paper":
    if computer == "rock":
        print("You Win!")
    else:
        print("Computer Wins!")

elif user == "scissors":
    if computer == "paper":
        print("You Win!")
    else:
        print("Computer Wins!")

else:
    print("Invalid Input!")
