# Группа Python0-62608/31МОп
# Выполнил Тикишев Марат
# 1. "Основы синтаксиса языка программирования Python"
# 1.1. Итоговое задание - Игра «Виселица»
import random

original_pics = [  # картинка "Виселица" - оригинал
    "   +---+ ",
    "   |   | ",
    "       | ",
    "       | ",
    "       | ",
    "       | ",
    "========="
]

change_pics = [  # элементы картинки "Виселица"
    (2, "   0   | "),
    (3, "   |   | "),
    (3, "  /|   | "),
    (3, "  /|\\  | "),
    (4, "  /    | "),
    (4, "  / \\  | "),
]

def get_valid_guess(used_letters):
    """Ввод и валидация буквы"""
    while True:
        guess = input("Введите букву: ").strip().lower()
        if len(guess) != 1:
            print("Пожалуйста, введите ровно одну букву.")
        elif "a" < guess < "z":
            print("Пожалуйста, введите русскую букву.")
        elif not guess.isalpha():
            print("Это не буква. Попробуйте снова.")
        elif guess in used_letters:
            print(f"Вы уже называли букву '{guess}'. Попробуйте другую.")
        else:
            return guess

# Загружаем слова из файла ----
input_file = "words.txt"
try:
    with open(input_file, "r", encoding="utf-8") as f:
        words = f.readlines()
except FileNotFoundError:
    print(f"Ошибка: Файл '{input_file}' не найден. Проверьте путь к файлу.")
    exit(1)

def start(original_pics,words):
    """Предварительные установки"""
    used_letters = set()  # использованные буквы
    guessed_letters = set()  # угаданные буквы
    wrong_attempts = 0  # неправильные/неудачные попытки
    game_pics = original_pics.copy()  # картинка "Виселица" - копия
    word = random.choice(words).replace(" ", "").strip()  # Заданное слово
    print("Добро пожаловать в игру «Виселица»!")  # Приветствие
    return used_letters, guessed_letters, wrong_attempts, game_pics, word

    # можно повторить, если игра запускается заново:
used_letters, guessed_letters, wrong_attempts, game_pics, word = start(original_pics, words)

while wrong_attempts <= 6:  # Основной игровой цикл, пока число попыток <= 6
    print(*game_pics, sep="\n")  # Рисуем "Виселицу"
    # Показываем текущее состояние слова: _ _ _ a _
    display = " ".join( letter if letter in guessed_letters else "_" for letter in word )
    print(f"Слово: {display}")
    print(f"Использованные буквы: {', '.join(sorted(guessed_letters)) or ''}")
    print(f"Осталось попыток: {6 - wrong_attempts}")

    # Ввод и валидация буквы
    guess = get_valid_guess(guessed_letters)
    # Добавляем букву в Список введенных букв:
    guessed_letters.add(guess)

    if guess not in word:  # Если буква не угадана, то пишем:
        print(f"\nБуквы '{guess}' нет в заданном слове.")
        # Рисуем еще один элемент "Виселицы":
        game_pics[change_pics[wrong_attempts][0]] = change_pics[wrong_attempts][1]
        # Увеличиваем число неправильных попыток:
        wrong_attempts += 1

        if wrong_attempts >= 6:
            # Если цикл закончился — проигрыш
            print(*game_pics, sep="\n") # Рисуем "Виселицу"
            print(f"\nВы проиграли! Заданное слово было: {word}")

    # Проверка победы
    if all(letter in guessed_letters for letter in word):
        print(f"\nПоздравляем! Вы угадали слово: {word}")
        wrong_attempts = 7

    # Продолжать игру?
    if wrong_attempts >= 6:
        answer_continue = True  # Продолжить ввод ответа
        while answer_continue:  # Цикл ввода ответа
            # Продолжать игру?
            answer = input("Хотите сыграть ещё раз? (да/нет): ").strip().lower()
            # Обработка ответа:
            if answer in ("да", "д", "yes", "y"):
                print("Начинаем игру заново!")
                used_letters, guessed_letters, wrong_attempts, game_pics, word =  (
                    start(original_pics, words))  # обновляем данные, случайное слово
                answer_continue = False  # Прекратить цикл ввода ответа.
            elif answer in ("нет", "н", "no", "n"):
                print("Игра завершена !!!")
                wrong_attempts = 7
                answer_continue = False  # Прекратить цикл ввода ответа.
                # break  # прерывание выполнение кода
            else:
                print("Пожалуйста, введите 'да' или 'нет'.")



