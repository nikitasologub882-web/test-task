import sys

file_path = sys.argv[1]  # берём путь к файлу из аргументов

with open(file_path, "r") as file:  # открываем файл для чтения
    nums = []  # создаём пустой список для чисел
    for line in file:  # читаем файл построчно
        nums.append(int(line))  # превращаем строку в число и добавляем в список

nums.sort()  # сортируем список по возрастанию

index = len(nums) // 2  # находим индекс середины

median = nums[index]  # берём элемент по этому индексу


moves = 0  # создаём счётчик ходов

for num in nums:  # проходим по каждому числу
    steps = abs(num - median)  # считаем шаги до медианы
    moves = moves + steps  # прибавляем к общему числу

if moves > 20:  # проверяем ограничение из условия
    print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
else:
    print(moves)

# Запуск
# python task4/task4.py task4/nums.txt