import random
import data
from config import LIVES
from rules import show_rules
from question import show_question, get_choice
from answer import process_answer
from result import show_results


def game_loop():
    shuffled = data.cases[:]
    random.shuffle(shuffled)
    total = len(shuffled)

    lives = LIVES
    score = 0
    correct = 0
    question_num = 0

    for case in shuffled:
        question_num += 1
        show_question(question_num, case, total, lives, score)
        answer = get_choice()
        lives, score, correct = process_answer(answer, case, lives, score, correct)
        if lives == 0:
            print("\nВы проиграли! Попробуйте еще раз")
            break
        else:
            input("\nНажмите Enter, чтобы продолжить...")

    return correct, score, lives, total

def play():
    show_rules()
    results = game_loop()
    show_results(*results)

play()
