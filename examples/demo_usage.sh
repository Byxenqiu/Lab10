# Примеры запуска утилиты textcli

# 1. Вывод справки
python main.py --help

# 2. Обработка текста с заменой
python main.py -i data/input.txt -o data/out.txt --replace-old "world" --replace-new "python"

# 3. Анализ текста
python main.py -i data/input.txt -m analyze