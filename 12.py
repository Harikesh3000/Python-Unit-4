import random

def make_deck():
    ranks = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
    suits = ['C','D','H','S']
    deck = [s+r for s in suits for r in ranks]
    random.shuffle(deck)
    return deck

def deal(cards_per_hand, players):
    deck = make_deck()
    hands = []

    for i in range(players):
        hand = []
        for j in range(cards_per_hand):
            hand.append(deck.pop())
        hands.append(hand)

    return hands

print(deal(5, 4))