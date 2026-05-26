def game():
    print("Player 1 select rock, paper, or scissors")
    game1 = input("Player 1: ").upper()
    print("Player 2 select rock, paper, or scissors")
    game2 = input("Player 2: ").upper()
    if game1 == game2:
        print("Draw")
    elif game1 == "ROCK" and game2 == "SCISSORS":
        print("Player 1 wins")
    elif game1 == "SCISSORS" and game2 == "PAPER":
        print("Player 1 wins")
    elif game1 == "PAPER" and game2 == "ROCK":
        print("Player 1 wins")
    else:
        print("Player 2 wins")
def game2():
    print("Player select rock, paper, or scissors")
    player = input("Player 1: ").upper()
    import random
    choices = ["ROCK", "PAPER", "SCISSORS"]
    computer = random.choice(choices)
    if player == computer:
        print("Draw")
    elif player == "ROCK" and computer == "SCISSORS":
        print("Player wins")
    elif player == "SCISSORS" and computer == "PAPER":
        print("Player wins")
    elif player == "PAPER" and computer == "ROCK":
        print("Player wins")
    else:
        print("Computer wins")
while True:
    print("ROCK, PAPER, SCISSORS")
    print("1. TO PLAY AGAINST TWO PEOPLE")
    print("2. TO PLAY AGAINST COMPUTER")
    print("3. TO EXIT")
    play = input("Type 1: ")
    if play.upper() == "1":
        game()
    elif play.upper() == "2":
        game2()
    elif play.upper() == "3":
        print("GOODBYE")
        break
    else:
        print("Invalid option")
        print("Select 1, 2 or 3")