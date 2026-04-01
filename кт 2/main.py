import hangman_module as hm

# Инициализация игры
word_dict, secret_word, hint, guessed_letters, wrong_guesses = hm.initialize_game()
game_over = False
result = ""

hm.display_message("=== ВИСЕЛИЦА ===\n")
hm.display_message("Добро пожаловать в игру!\n")

# Основной игровой цикл
while not game_over:
    hm.display_game_state(wrong_guesses, 
                          hm.update_displayed_word(secret_word, guessed_letters),
                          guessed_letters,
                          hint)
    
    guess = hm.get_player_guess(guessed_letters)
    wrong_guesses = hm.process_guess(guess, secret_word, guessed_letters, wrong_guesses)
    
    game_over, result = hm.check_game_over(secret_word, guessed_letters, wrong_guesses, hm.MAX_GUESSES)
    
    if game_over:
        if result == "win":
            hm.display_game_state(wrong_guesses,
                                 hm.update_displayed_word(secret_word, guessed_letters),
                                 guessed_letters,
                                 hint)
            hm.display_message("\n*** ВЫ ПОБЕДИЛИ! ***")
            hm.display_message("\nЗагаданное слово было: " + secret_word)
        else:
            hm.display_gallows(wrong_guesses)
            hm.display_message("\n*** Конец Игре! ***")
            hm.display_message("\nЗагаданное слово было: " + secret_word)
        
        if not hm.ask_play_again():
            hm.display_message("\nСпасибо! До свидания!")
            break
        else:
            hm.display_message("\n" + "="*40)
            hm.display_message("\nНовая игра начинается!\n")
            secret_word = hm.get_random_word(word_dict)
            hint = word_dict[secret_word]
            guessed_letters, wrong_guesses, game_over = hm.reset_game_state()
            result = ""