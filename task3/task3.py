import json  # модуль для работы с JSON (чтение и запись файлов)
import sys   # модуль для получения аргументов из командной строки


def fill_values(tests_list, values_dict):
    for test in tests_list:
        test_id = test["id"]  # id текущего теста

        if test_id in values_dict:
            test["value"] = values_dict[test_id]  # подставляем значение

        if "values" in test:
            fill_values(test["values"], values_dict)  # рекурсия для вложенных тестов


# получаем имена файлов из аргументов
values_file = sys.argv[1] # первый аргумент — values.json (где лежат id → value)
tests_file = sys.argv[2] # второй аргумент — tests.json (структура тестов)
report_file = sys.argv[3] # третий аргумент — report.json (куда будем записывать результат)


# читаем values.json
with open(values_file, "r") as file:
    values_data = json.load(file)


# читаем tests.json
with open(tests_file, "r") as file:
    tests_data = json.load(file)

# создаём словарь id → value
values_dict = {}

for item in values_data["values"]:
    key = item["id"]
    value = item["value"]
    values_dict[key] = value

# заполняем тесты значениями
fill_values(tests_data["tests"], values_dict)
# передаём:
# 1) список тестов
# 2) словарь id → value


# записываем результат в report.json
with open(report_file, "w") as file:
    json.dump(tests_data, file, indent=2)


# Запуск
# python task3/task3.py task3/values.json task3/tests.json task3/report.json