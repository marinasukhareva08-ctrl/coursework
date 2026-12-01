#Разработка программы для анализа текстовых файлов (частота слов, статистика, поиск по ключевым словам).
#1.прочитать файл
#2.посчитать количество слов и символов
#3.символы без пробелов
#4.количество строк
#5.предложение ( по . ! ?)
#6.поиск по ключевым словам(указать номер строки и номер слова):
 #1.вывести текст на экран
 #2.прочитать слово от пользователя
 #3.выделить слово
import os

file_names = os.listdir()
for i,file in enumerate(file_names,1):
    print(f"{i}.{file}")
file_number = input("Выберите файл: ")
file_name = file_names[int(file_number)-1]


with open(file_name, "r", encoding="utf-8") as file:
    word_count = 0
    symbol_count = 0
    symbol_without_a_space_count = 0
    row_count = 0
    sentences_with_period_count = 0
    sentences_with_exclamation_count = 0
    sentences_with_question_count = 0
    for line in file:
        words = line.split()
        length = len(words)
        word_count = word_count + length
        symbol_count = symbol_count + len(line.strip())
        row_count += 1
        if line.strip().endswith("."):
            sentences_with_period_count += 1
        if line.strip().endswith("!"):
            sentences_with_exclamation_count += 1
        if line.strip().endswith("?"):
            sentences_with_question_count += 1
        for ch in line:
            if not ch.isspace():
                symbol_without_a_space_count += 1
    print("Количество слов: ", word_count)
    print("Количество символов: ", symbol_count)
    print("Количество символов без пробела: ", symbol_without_a_space_count)
    print("Количество строк: ", row_count)
    print("Количество предложений с точкой: ", sentences_with_period_count)
    print("Количество предложений с восклицательным знаком: ", sentences_with_exclamation_count)
    print("Количество предложений с вопросительным знаком: ", sentences_with_question_count)

    file.seek(0)
    word = input("Введите слово: ")
    text = file.read().replace(word, f"\033[31m{word}\033[0m")
    print(text)








