import random


WORDS_FILE = "words.txt"
STAGES_FOLDER = "stages/"
STAGE_PREFIX = "stage_"
STAGE_EXTENSION = ".txt"

MAX_MISTAKES = 6
EMPTY_SYMBOL = "_"
SPACE_SYMBOL = " "
LETTER_SEPARATOR = " "

WELCOME_TEXT = "Игра Виселица на поле чудес"
INPUT_TEXT = "Введите букву: "
WIN_TEXT = "Вы победили! Загаданное слово: "
LOSE_TEXT = "Вы проиграли! Загаданное слово было: "
ALREADY_USED_TEXT = "Вы уже вводили эту букву"
CORRECT_TEXT = "Есть такая буква!"
WRONG_TEXT = "Такой буквы нет!"
CURRENT_WORD_TEXT = "Слово: "
USED_LETTERS_TEXT = "Использованные буквы: "
MISTAKES_TEXT = "Ошибки: "
INCORRECT_INPUT_TEXT = "Введите одну букву"


def read_words_from_file():
    file = open(WORDS_FILE, "r", encoding="utf-8")
    words = file.read().splitlines()
    file.close()

    return words


def choose_word():
    words = read_words_from_file()
    word = random.choice(words)

    return word.lower()


def read_stage(mistakes):
    file_name = STAGES_FOLDER + STAGE_PREFIX + str(mistakes) + STAGE_EXTENSION

    file = open(file_name, "r", encoding="utf-8")
    stage = file.read()
    file.close()

    return stage


def show_stage(mistakes):
    stage = read_stage(mistakes)
    print(stage)


def create_hidden_word(word, guessed_letters):
    result = ""

    for letter in word:
        if letter in guessed_letters:
            result += letter + LETTER_SEPARATOR
        else:
            result += EMPTY_SYMBOL + LETTER_SEPARATOR

    return result


def show_game_info(word, guessed_letters, used_letters, mistakes):
    hidden_word = create_hidden_word(word, guessed_letters)

    print(CURRENT_WORD_TEXT + hidden_word)
    print(USED_LETTERS_TEXT + ", ".join(used_letters))
    print(MISTAKES_TEXT + str(mistakes) + "/" + str(MAX_MISTAKES))


def get_user_letter():
    letter = input(INPUT_TEXT)
    letter = letter.lower()

    return letter


def is_correct_input(letter):
    return len(letter) == 1 and letter.isalpha()


def is_letter_used(letter, used_letters):
    return letter in used_letters


def add_used_letter(letter, used_letters):
    used_letters.append(letter)


def add_guessed_letter(letter, guessed_letters):
    guessed_letters.append(letter)


def is_letter_in_word(letter, word):
    return letter in word


def is_word_guessed(word, guessed_letters):
    for letter in word:
        if letter not in guessed_letters:
            return False

    return True


def process_letter(letter, word, guessed_letters, used_letters):
    add_used_letter(letter, used_letters)

    if is_letter_in_word(letter, word):
        add_guessed_letter(letter, guessed_letters)
        print(CORRECT_TEXT)

        return 0

    print(WRONG_TEXT)

    return 1


def show_result(word, guessed_letters):
    if is_word_guessed(word, guessed_letters):
        print(WIN_TEXT + word)
    else:
        print(LOSE_TEXT + word)


def game_loop(word):
    guessed_letters = []
    used_letters = []
    mistakes = 0

    show_stage(mistakes)

    while mistakes < MAX_MISTAKES and not is_word_guessed(word, guessed_letters):
        show_game_info(word, guessed_letters, used_letters, mistakes)

        letter = get_user_letter()

        if not is_correct_input(letter):
            print(INCORRECT_INPUT_TEXT)
            continue

        if is_letter_used(letter, used_letters):
            print(ALREADY_USED_TEXT)
            continue

        mistakes += process_letter(letter, word, guessed_letters, used_letters)

        show_stage(mistakes)

    show_result(word, guessed_letters)


def start_game():
    print(WELCOME_TEXT)

    word = choose_word()

    game_loop(word)