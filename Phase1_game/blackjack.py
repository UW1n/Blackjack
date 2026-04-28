#later version i would like it to just request us to enter our and dealers card and give advice on what to do
#This is for laerning

import random

def calculate_total(hand):
    total = 0
    aces = 0

    for card in hand:
        total += card
        if card == 11:
            aces += 1

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total

def main():
    cards = [2,3,4,5,6,7,8,9,10,10,10,10,11]

    player_cards = []
    dealer_cards = []


    for i in range(2):
        dealer_cards.append(random.choice(cards))

    print("Dealer shows:", dealer_cards[0])



    for i in range(2):
        player_cards.append(random.choice(cards))

    print("Your cards:", player_cards)
    p_total = calculate_total(player_cards)

    print("Your total:", p_total)

    while True:
        if p_total > 21:
            print("You busted. You lose :)")
            break

        action = input("Hit (h) / Stand (s): ").lower()

        if action == "h":
            card = random.choice(cards)
            player_cards.append(card)

            print("Drew:", card)

            p_total = calculate_total(player_cards)
            print("Total:", p_total)

        elif action == "s":
            print("You stand with:", p_total)
            break

        else:
            print("Invalid input!")




    d_total = calculate_total(dealer_cards)

    while d_total < 17:
        dealer_cards.append(random.choice(cards))
        d_total = calculate_total(dealer_cards)
        print("Dealer shows:", dealer_cards)
        print(d_total)

    if d_total > 21:
        print("Dealer busts! You win :)")
    elif p_total <= 21 and d_total <= 21:
        print("\nFinal Results:")
        print("Player:", p_total)
        print("Dealer:", d_total)

        if p_total > d_total:
            print("You win :)")
        elif p_total < d_total:
            print("You lose :)")
        else:
            print("Push (tie)")


if __name__ == "__main__":
    main()