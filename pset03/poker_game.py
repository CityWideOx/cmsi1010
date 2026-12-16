from cards import deal, poker_classification

MIN_PLAYERS = 2
MAX_PLAYERS = 10
HAND_SIZE = 5
QUIT_WORDS = ("bye", "exit")


def get_player_count(response):
    """Return the number of players as an int,
    or None if the input is invalid."""
    try:
        count = int(response)
    except ValueError:
        print("Please enter a whole number, or 'bye' to quit.")
        return None
    if not MIN_PLAYERS <= count <= MAX_PLAYERS:
        print(
            f"The number of players must be between "
            f"{MIN_PLAYERS} and {MAX_PLAYERS}."
        )
        return None
    return count


def play_round(player_count):
    """Shuffle a new deck, deal a hand to each player,
    and print each hand with its classification."""
    hands = deal(player_count, HAND_SIZE)
    for hand in hands:
        hand_text = " ".join(str(card) for card in hand)
        print(f"{hand_text} is a {poker_classification(hand)}")
    print()


def main():
    while True:
        try:
            response = input(
                f"Enter the number of players ({MIN_PLAYERS}-{MAX_PLAYERS}): "
            ).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if response in QUIT_WORDS:
            break

        player_count = get_player_count(response)
        if player_count is not None:
            play_round(player_count)


if __name__ == "__main__":
    main()