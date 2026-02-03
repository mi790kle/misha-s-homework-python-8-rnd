import random
_round: int = 0
p_score: int = 0
c_score: int = 0
J: int = 11
Q: int = 12
K: int = 13
A: int = 14
print("--- Welcome to the Card Battle! First to 10 points wins. ---")
while True:
    _round += 1
    _ = input("For next round press Enter ")
    print(">>>> Round", _round, "<<<<")
    print()
    suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
    player = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A])
    if player == J:
        print("Your card is ", "J", suit)
    elif player == Q:
        print("Your card is ", "Q", suit)
    elif player == K:
        print("Your card is ", "K", suit)
    elif player == A:
        print("Your card is ", "A", suit)
    else:
        print("Your card is ", player,  suit)

    c_suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
    computer = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A])
    if computer == J:
        print("Computer's card is ", "J", suit)
    elif computer == Q:
        print("Computer's card is ", "Q", suit)
    elif computer == K:
        print("Computer's card is ", "K", suit)
    elif computer == A:
        print("Computer's card is ", "A", suit)
    else:
        print("Computer's card is ", computer, suit)


    if player > computer:
        print("You win this round!")
        p_score += 1
    elif player == computer:
        print("Draw!")
    else:
        print("Computer wins this round!")
        c_score += 1
    print("You - ", p_score, "|Computer - ", c_score)
    print("-" * 26)
    if p_score == 10:
        print("You win the tournament!")
        break
    elif c_score == 10:
        print("Computer wins the tournament")
        break