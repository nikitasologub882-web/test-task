import sys

def check_point(x, y, x0, y0, a, b):
    # x, y - координаты текущей точки
    # x0, y0 - координаты центра эллипса
    # a, b - параметры эллипса из файла

    # Считаем значение по формуле эллипса.
    result = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)

    # abs(result - 1) < 0.000001 означает: "результат очень близок к 1"
    if abs(result - 1) < 0.000001:
        return 0  # 0 по условию задачи = точка лежит на эллипсе
    elif result < 1:
        return 1  # 1 по условию задачи = точка внутри эллипса
    else:
        return 2  # 2 по условию задачи = точка снаружи эллипса


# запуск аргументов
ellipse_file = sys.argv[1]  # имя файла с параметрами эллипса
points_file = sys.argv[2]   # имя файла с точками

# читаем параметры эллипса
with open(ellipse_file, "r") as file:
    lines = file.readlines()
    x0, y0 = map(float, lines[0].split())
    a, b = map(float, lines[1].split())


# Создаём пустой список, куда будем складывать точки
points = []

# Открываем файл с точками
with open(points_file, "r") as file:
    for line in file:
        # Разбиваем строку по пробелу и превращаем значения в числа
        x, y = map(float, line.split())
        # Добавляем точку в список points
        points.append((x, y))

# проверяем каждую точку
for x, y in points:
    print(check_point(x, y, x0, y0, a, b))


# запуск
# python task2/task2.py task2/ellipse.txt task2/points.txt