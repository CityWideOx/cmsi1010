import random

words = {
    "noun": ["dog", "carrot", "chair", "toy", "rice cake", "umbrella", "piano", "sandwich", "cloud", "bicycle"],
    "verb": ["ran", "barked", "squeaked", "flew", "fell", "whistled", "danced", "exploded", "melted", "bounced"],
    "adjective": ["small", "great", "fuzzy", "funny", "light", "enormous", "wobbly", "ancient", "sparkly", "grumpy"],
    "preposition": ["through", "over", "under", "beyond", "across", "beside", "inside", "around", "toward", "beneath"],
    "adverb": ["barely", "mostly", "easily", "already", "just", "quietly", "furiously", "accidentally", "cheerfully", "suddenly"],
    "color": ["pink", "blue", "mauve", "red", "transparent", "golden", "neon green", "pitch black", "silvery", "orange"],
    "place": ["the park", "the kitchen", "outer space", "the library", "a volcano", "the grocery store", "the moon", "a swamp"],
    "name": ["Gerald", "Beatrice", "Mango", "Professor Boop", "Sir Fluffington", "Karen", "Dave", "Zorp"],
    "animal": ["penguin", "raccoon", "capybara", "flamingo", "hamster", "narwhal", "sloth", "platypus"],
    "exclamation": ["Oh no!", "Incredible!", "Wow!", "Unbelievable!", "What?!", "Yikes!", "Amazing!", "Oh dear!"]
}

templates = [
    "exclamation name the color animal verb adverb preposition the adjective noun in place",
    "Yesterday a adjective animal verb preposition place while a color noun watched",
    "name verb adverb and dropped a color noun preposition the adjective place",
    "The adjective animal and the color noun verb together adverb in place",
    "exclamation a noun just verb preposition name in place",
    "name the adjective name verb a color animal adverb preposition place",
]


def random_sentence():
    template = random.choice(templates)
    sentence = []
    for token in template.split():
        if token in words:
            sentence.append(random.choice(words[token]))
        else:
            sentence.append(token)
    return " ".join(sentence) + "."


for _ in range(5):
    print(random_sentence())

def random_paragraph():
    num_sentences = random.randint(3, 8)
    sentences = []
    for _ in range(num_sentences):
        sentences.append(random_sentence())
    return " ".join(sentences)