from dataclasses import dataclass
from random import shuffle


@dataclass(frozen=True)
class Card:
    suit: str  # One of "S", "H", "D", "C"
    rank: int  # 1 (Ace) through 13 (King)

    def __post_init__(self):
        if self.suit not in ("S", "H", "D", "C"):
            raise ValueError("suit must be one of 'S', 'H', 'D', 'C'")
        if self.rank not in range(1, 14):
            raise ValueError("rank must be an integer between 1 and 13")

    def __str__(self):
        # Map suit letters to Unicode symbols
        suit_str = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[self.suit]
        # Face cards and Ace get labels; numbered cards use their rank
        rank_str = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(self.rank, str(self.rank))
        return f"{rank_str}{suit_str}"


def standard_deck():
    """Return a list of all 52 cards in order: spades, hearts, diamonds, clubs."""
    return [Card(suit, rank) for suit in "SHDC" for rank in range(1, 14)]


def shuffled_deck():
    """Return a shuffled list of all 52 cards."""
    cards = standard_deck()
    shuffle(cards)
    return cards


def deal_one_five_card_hand():
    """Return a set of 5 cards dealt from the top of a shuffled deck."""
    deck = shuffled_deck()
    return set(deck[:5])


def test_standard_deck():
    deck = standard_deck()
    assert isinstance(deck, list)
    assert len(deck) == 52
    assert all(isinstance(card, Card) for card in deck)
    # Check that the cards come out in the expected order
    deck_as_string = ''.join(str(card) for card in deck)
    assert deck_as_string == (
        "A♠2♠3♠4♠5♠6♠7♠8♠9♠10♠J♠Q♠K♠"
        "A♥2♥3♥4♥5♥6♥7♥8♥9♥10♥J♥Q♥K♥"
        "A♦2♦3♦4♦5♦6♦7♦8♦9♦10♦J♦Q♦K♦"
        "A♣2♣3♣4♣5♣6♣7♣8♣9♣10♣J♣Q♣K♣")


def test_shuffled_deck():
    deck = standard_deck()
    assert isinstance(deck, list)
    assert len(deck) == 52
    shuffled = shuffled_deck()
    assert isinstance(shuffled, list)
    assert len(shuffled) == 52
    # Every card from the standard deck should still be present after shuffling
    for suit in "SHDC":
        for rank in range(1, 14):
            assert Card(suit, rank) in shuffled


def test_deal_one_five_card_hand():
    hand = deal_one_five_card_hand()
    assert isinstance(hand, set)
    assert len(hand) == 5
    assert all(isinstance(card, Card) for card in hand)

def deal_two_five_card_hands():
    """Return two non-overlapping sets of 5 cards dealt from a shuffled deck."""
    deck = shuffled_deck()
    hand1 = set(deck[:5])
    hand2 = set(deck[5:10])
    return hand1, hand2


def test_deal_two_five_card_hands():
    hand1, hand2 = deal_two_five_card_hands()
    # Both hands are sets of 5 cards
    assert isinstance(hand1, set)
    assert isinstance(hand2, set)
    assert len(hand1) == 5
    assert len(hand2) == 5
    assert all(isinstance(card, Card) for card in hand1)
    assert all(isinstance(card, Card) for card in hand2)
    # No card appears in both hands
    assert hand1.isdisjoint(hand2)