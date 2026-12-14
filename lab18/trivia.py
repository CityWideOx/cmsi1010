import requests
import random
from urllib.parse import unquote


def fetch_raw_question():
    """Fetch a single raw question from the OpenTDB API."""
    url = "https://opentdb.com/api.php?amount=1&type=multiple&encode=url3986"
    response = requests.get(url)
    if response.status_code != 200:
        raise ValueError(f'API error: {response.status_code}')
    body = response.json()
    if body['response_code'] != 0:
        raise ValueError(f'OpenTDB error: {body["response_code"]}')
    return body['results'][0]


def decode_question(raw):
    """Decode a URL-encoded question dict into plain strings."""
    return {
        'category': unquote(raw['category']),
        'difficulty': unquote(raw['difficulty']),
        'question': unquote(raw['question']),
        'correct_answer': unquote(raw['correct_answer']),
        'incorrect_answers': [unquote(ans) for ans in raw['incorrect_answers']],
    }


def get_question():
    """Fetch and decode a single trivia question."""
    return decode_question(fetch_raw_question())


def display_question(question, correct, incorrect):
    """Print the question and return a dict mapping A/B/C/D to answers."""
    print(f"\nScore: {correct} correct, {incorrect} incorrect")
    print(f"Category: {question['category']}  |  Difficulty: {question['difficulty']}")
    print(f"\n{question['question']}\n")

    all_answers = question['incorrect_answers'] + [question['correct_answer']]
    random.shuffle(all_answers)
    labels = ['A', 'B', 'C', 'D']

    answer_map = {}
    for label, answer in zip(labels, all_answers):
        print(f"  {label}. {answer}")
        answer_map[label] = answer

    return answer_map


def ask_question(correct, incorrect):
    """Fetch, display, and score one question. Returns updated (correct, incorrect, keep_going)."""
    question = get_question()
    answer_map = display_question(question, correct, incorrect)

    while True:
        guess = input("\nYour answer (A/B/C/D or Q to quit): ").strip().upper()
        if guess in ('Q', 'X'):
            return correct, incorrect, False
        if guess in answer_map:
            break
        print("Please enter A, B, C, or D.")

    if answer_map[guess] == question['correct_answer']:
        print("Correct! ✓")
        correct += 1
    else:
        print(f"Wrong! The correct answer was: {question['correct_answer']}")
        incorrect += 1

    return correct, incorrect, True


print("Welcome to Trivia! Enter Q or X at any time to quit.\n")
correct = 0
incorrect = 0
while True:
    correct, incorrect, keep_going = ask_question(correct, incorrect)
    if not keep_going:
        break

total = correct + incorrect
print(f"\nFinal score: {correct}/{total} correct")
if total > 0:
    print(f"Accuracy: {correct / total * 100:.0f}%")
print("Thanks for playing!")