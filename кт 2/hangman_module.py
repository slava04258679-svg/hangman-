MAX_GUESSES = 6
GALLOWS_FOLDER = "gallows_art/"
WORDS_FILE = "words.txt"

def load_gallows_stage(stage_number):
    """виселица из файла"""
    filename = GALLOWS_FOLDER + "stage_" + str(stage_number) + ".txt"
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()

def load_words():
    """слова и подсказки"""
    words_dict = {}
    with open(WORDS_FILE, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if line:
                parts = line.split(':')
                if len(parts) == 2:
                    word = parts[0].lower()
                    hint = parts[1]
                    words_dict[word] = hint
    return words_dict

def get_random_word(words_dict):
    """случайное слово"""
    import random
    keys_list = list(words_dict.keys())
    index = random.randint(0, len(keys_list) - 1)
    return keys_list[index]

def check_letter_in_word(letter, word):
    """Проверить есть ли буква в слове"""
    return letter in word

def update_displayed_word(word, guessed_letters):
    """отображение слова с угаданными буквами"""
    display = ""
    for char in word:
        if char in guessed_letters:
            display = display + char + " "
        else:
            display = display + "_ "
    return display.strip()

def is_word_complete(word, guessed_letters):
    """Проверить угадано ли всё слово"""
    for char in word:
        if char not in guessed_letters:
            return False
    return True

def validate_guess(guess, already_guessed):
    """корректность буквы"""
    if len(guess) != 1:
        return False, "Введите только одну букву"
    if guess in already_guessed:
        return False, "Вы уже вводили эту букву"
    if not guess.isalpha():
        return False, "Введите букву русского или английского алфавита"
    return True, ""

def get_player_guess(already_guessed):
    """Получить букву от игрока"""
    while True:
        guess = input("Введите букву: ").lower()
        is_valid, message = validate_guess(guess, already_guessed)
        if is_valid:
            return guess
        print(message)

def ask_play_again():
    """снова или нет """
    response = input("Играть снова? (да/нет): ").lower()
    if response.startswith('д') or response.startswith('y'):
        return True
    return False

def display_message(message):
    """Вывести сообщение игроку"""
    print(message)

def display_gallows(stage):
    """Показать текущий этап виселицы"""
    gallows_art = load_gallows_stage(stage)
    print(gallows_art)

def display_game_state(stage, displayed_word, guessed_letters, hint):
    """Показать полное состояние игры"""
    display_gallows(stage)
    print("\nСлово: " + displayed_word)
    sorted_letters = sorted(guessed_letters)
    letters_str = ", ".join(sorted_letters)
    print("Угаданные буквы: " + letters_str)
    print("Подсказка: " + hint)
    print("\n" + "="*40 + "\n")

def initialize_game():
    """Инициализировать новую игру"""
    word_dict = load_words()
    secret_word = get_random_word(word_dict)
    hint = word_dict[secret_word]
    guessed_letters = set()
    wrong_guesses = 0
    return word_dict, secret_word, hint, guessed_letters, wrong_guesses

def process_guess(guess, secret_word, guessed_letters, wrong_guesses):
    """Обработать ход игрока"""
    guessed_letters.add(guess)
    if not check_letter_in_word(guess, secret_word):
        wrong_guesses = wrong_guesses + 1
    return wrong_guesses

def check_game_over(secret_word, guessed_letters, wrong_guesses, max_guesses):
    """Проверить закончилась ли игра"""
    if is_word_complete(secret_word, guessed_letters):
        return True, "win"
    if wrong_guesses >= max_guesses:
        return True, "lose"
    return False, ""

def reset_game_state():
    """Сбросить состояние для новой игры"""
    return set(), 0, False