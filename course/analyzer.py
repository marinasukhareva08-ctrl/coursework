#Разработка программы для анализа текстовых файлов (частота слов, статистика, поиск по ключевым словам).
#1.прочитать файл
#2.посчитать количество слов и символов
#3.символы без пробелов
#4.количество строк
#5.предложение ( по . ! ?)
#6.поиск по ключевым словам(указать номер строки и номер слова)

with open("text.txt", "r", encoding="utf-8") as file:
    count = 0
    for line in file:
        words = line.split()
        length = len(words)
        count = count + length
    print("Количество слов: ", count)

    count = 0
    file.seek(0)
    for line in file:
        len(line)
        count = count + len(line.strip())
    print("Количество символов: ", count)

    count = 0
    file.seek(0)
    for line in file:
        for ch in line:
            if not ch.isspace():
                count += 1
    print("Количество символов без пробела: ", count)

    count = 0
    file.seek(0)
    for line in file:
        count += 1
    print("Количество строк: ", count)

    count = 0
    count2 = 0
    count3 = 0
    file.seek(0)
    for line in file:
        if line.strip().endswith("."):
            count += 1
        if line.strip().endswith("!"):
            count2 += 1
        if line.strip().endswith("?"):
            count3 += 1
    print("Количество предложений с точкой: ", count)
    print("Количество предложений с восклицательным знаком: ", count2)
    print("Количество предложений с вопросительным знаком: ", count3)








