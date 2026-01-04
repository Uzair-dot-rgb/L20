import random
options = ["rock", "paper", "scissors"]
user_input = input("Enter rock, paper, or scissors : ")
computer_output = random.choice(options)
print("Computer chose : ", computer_output)
print("You chose : ", user_input)
if user_input == computer_output:
    print("tie")
elif user_input == "rock" and computer_output == "scissors":
    print("rock smashes sissors, you win!")
elif user_input == "paper" and computer_output == "rock":
    print("paper covers rock, you win!")
elif user_input == "scissors" and computer_output == "paper":
    print("scissors cut paper, you win!")
else:
    print("you lose!")