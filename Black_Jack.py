import random
p1_cards = " "
p2_cards = " "
player_1 = 0
player_2 = 0
cards: list = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"]
suits: list = ["❤️", "♦️", "♣️", "♠️"]
while True:
    if player_1 >= 21 or player_2 >= 21:
        break
    for i in range(2):
        suit = random.choice(suits)
        card = random.choice(cards)
        p1_cards = p1_cards + str(card) + suit + " "
        if card == "J" or card == "Q" or card == "K":
            player_1 += 10
        elif card == "A":
            player_1 += 1
        else:
            player_1 += card
    print("Player 1 cards are ", p1_cards)
    print("Player 1 score is = ", player_1)
    print("|check = 1|","or"," |Fold = 0|")
    _ = int(input())
    while True:
        if _ != 1 and _ != 0:
            _ = int(input("I said 1 or 0 !!"))
            continue
        elif _ == 1:
            suit = random.choice(suits)
            card = random.choice(cards)
            p1_cards = p1_cards + str(card) + suit + " "
            if card == "J" or card == "Q" or card == "K":
                player_1 += 10
            elif card == "A":
                player_1 += 1
            else:
                player_1 += card

            if player_1 > 21:
                print("Player 1 lost!")
                break
            elif player_1 == 21:
                print("Player 1 win!")
                break
            else:
                print("Player 1 cards are ", p1_cards)
                print("Player 1 score is= ", player_1)
                print("|check = 1|", "or", " |Fold = 0|")
                _ = int(input())
                continue
        elif _ == 0:
            break
    if player_1 < 21:
        for k in range(2):
            suit = random.choice(suits)
            card = random.choice(cards)
            p2_cards = p2_cards + str(card) + suit + " "
            if card == "J" or card == "Q" or card == "K":
                player_2 += 10
            elif card == "A":
                player_2 += 1
            else:
                player_2 += card
        print("Player 1 cards are ", p2_cards)
        print("Player 2 score is= ", player_2)
        print("|check = 1|", "or", " |Fold = 0|")
        _ = int(input())
        while True:
            if _ != 1 and _ != 0:
                _ = int(input("I said 1 or 0 !!"))
            elif _ == 1:
                suit = random.choice(suits)
                card = random.choice(cards)
                p2_cards = p2_cards + str(card) + suit + " "
                if card == "J" or card == "Q" or card == "K":
                    player_2 += 10
                elif card == "A":
                    player_2 += 1
                else:
                    player_2 += card
                if player_2 > 21:
                    print("Player 2 lost!")
                    break
                elif player_2 == 21:
                    print("Player 2 win!")
                    break
                else:
                    print("Player 2 score is= ", player_2)
                    print("|check = 1|", "or", " |Fold = 0|")
                    _ = int(input())
                    continue
            elif _ == 0:
                break
        if player_2 < 21:
            if player_1 > player_2:
                print("The first player wins!")
            elif player_1 == player_2:
                print("Draw!")
            else:
                print("The second player wins!")
        break