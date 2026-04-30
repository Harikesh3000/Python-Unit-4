import random

def make_deck():
    ranks = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
    suits = ['C','D','H','S']
    
    deck = []
    for s in suits:
        for r in ranks:
            deck.append(s + r)
    
    random.shuffle(deck)
    return deck

deck = make_deck()
print("First card:", deck.pop())