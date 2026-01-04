import random
playing = True
answer = str(random.randint(10,20))
print("You have to guess the number I'm thinking of between 10 and 20. You win when you guess my number.")
while playing:
    player_guess = input("Enter your guess : ")
    if player_guess == answer:
        print("You won. My number was ", answer)
        break
    else:
        print("Wrong guess, try again.")
    