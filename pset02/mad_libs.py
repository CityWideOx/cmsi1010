import random


templates = [
    {
        "text": "The :color :animal :verb over the :adjective :plant.",
        "author": "Anonymous",
    },
    {
        "text": "A :adjective :person once :verb a :color :animal in :place.",
        "author": "Anonymous",
    },
    {
        "text": "Every :day, the :adjective :animal would :verb through the :place.",
        "author": "Anonymous",
    },
    {
        "text": "The :noun and the :noun2 :verb together under a :adjective :noun3.",
        "author": "Anonymous",
    },
    {
        "text": "Once upon a time, a :adjective :person :verb into a :place and found a :color :noun.",
        "author": "Anonymous",
    },
    {
        "text": "The :adjective :person :verb loudly while carrying a :color :noun through :place.",
        "author": "Anonymous",
    },
    {
        "text": "In :place, a :color :animal learned to :verb and became very :adjective.",
        "author": "Anonymous",
    },
    {
        "text": "A :adjective :noun is worth two :adjective2 :noun2 in :place.",
        "author": "Anonymous",
    },
    {
        "text": "The :person :verb the :color :noun and then :verb2 into the :adjective :place.",
        "author": "Anonymous",
    },
    {
        "text": "Never :verb a :adjective :animal without first :verb_ing in :place.",
        "author": "Anonymous",
    },
]

yes_answers = {"yes", "y", "sí", "si", "oui", "yep", "yeah", "yup", "sure", "absolutely"}


def get_user_word(prompt):
    """Prompt the user for a word and return it once it passes the length check."""
    while True:
        word = input(f"  Enter {prompt}: ").strip()
        if 1 <= len(word) <= 30:
            return word
        print("  Please enter a word between 1 and 30 characters long.")


def play():
    """Pick a random template, collect words from the user, and print the result."""
    template = random.choice(templates)
    words = template["text"].split()

    filled = {}
    print("\nFill in the blanks!\n")
    for word in words:
        if word.startswith(":"):
            placeholder = word.rstrip(".,!?;:")
            if placeholder not in filled:
                label = placeholder[1:]
                article = "an" if label[0] in "aeiou" else "a"
                filled[placeholder] = get_user_word(f"{article} {label}")

    result = []
    for word in words:
        if word.startswith(":"):
            placeholder = word.rstrip(".,!?;:")
            punctuation = word[len(placeholder):]
            result.append(filled[placeholder] + punctuation)
        else:
            result.append(word)

    print("\n" + " ".join(result))
    print(f"\nTemplate by: {template['author']}")


def main():
    """Run the Mad Libs game, repeating until the user chooses to stop."""
    print("Welcome to Mad Libs!")
    while True:
        play()

        print("\n")
        again = input("Do you want to play again? ").strip().lower()
        if again not in yes_answers:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()