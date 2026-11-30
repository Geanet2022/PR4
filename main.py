from random import randint
from math import isfinite

def read_size():
    while True:
        try:
            rows = int(input("Количество строк (высота): "))
            columns = int(input("Количество столбцов (ширина): "))
            if rows > 0 and columns > 0:
                return rows, columns
        except ValueError:
            pass
        print("Введите целые положительные числа.")

def create_array(rows, columns):
    while True:
        print("\n1. Вручную")
        print("2. Автоматически")
        print("0. Назад")
        choice = input("Выбор: ")

        if choice == "0":
            return None

        if choice == "1" or choice == "2":
            array = []
            for i in range(rows):
                row = []
                for j in range(columns):
                    if choice == "1":
                        while True:
                            try:
                                number = float(input(f"array[{i}][{j}] = ").replace(",", "."))
                                if isfinite(number):
                                    break
                            except ValueError:
                                pass
                            print("Введите действительное число.")
                    else:
                        number = randint(0, 100)
                    row.append(number)
                array.append(row)
            print("Массив создан.")
            return array

        print("Нет такого пункта.")

def show_array(array):
    for row in array:
        for number in row:
            print(f"{number:.6g}", end="\t")
        print()

def column_averages(array):
    for j in range(len(array[0])):
        total = 0
        for i in range(len(array)):
            total += array[i][j]
        average = total / len(array)
        print(f"Столбец {j + 1}: {average:.6g}")

def divide_by_max(array):
    biggest = array[0][0]
    for row in array:
        for number in row:
            if abs(number) > abs(biggest):
                biggest = number

    if biggest == 0:
        print("Нельзя делить на ноль: все элементы равны нулю.")
        return

    new_array = []
    for row in array:
        new_row = []
        for number in row:
            new_row.append(number / biggest)
        new_array.append(new_row)

    print(f"Наибольший по модулю элемент: {biggest:.6g}")
    show_array(new_array)

def swap_rows(array):
    array[0], array[-1] = array[-1], array[0]
    print("Первая и последняя строки поменялись местами:")
    show_array(array)

def row_with_max_sum(array):
    best_row = 0
    max_sum = sum(array[0])
    for i in range(len(array)):
        row_sum = sum(array[i])
        if row_sum > max_sum:
            max_sum = row_sum
            best_row = i

    print(f"Номер строки: {best_row + 1}")
    print(f"Сумма: {max_sum:.6g}")
    show_array([array[best_row]])

def row_with_max_average(array):
    best_row = 0
    max_average = sum(array[0]) / len(array[0])
    for i in range(len(array)):
        average = sum(array[i]) / len(array[i])
        if average > max_average:
            max_average = average
            best_row = i

    print(f"Номер строки: {best_row + 1}")
    print(f"Среднее арифметическое: {max_average:.6g}")

def functions_menu(array):
    while True:
        print("\nВыполнение функций")
        print("a. №13. Среднее арифметическое каждого столбца")
        print("b. №14. Деление на наибольший по модулю элемент")
        print("c. №18. Перестановка первой и последней строк")
        print("d. №20. Строка с наибольшей суммой")
        print("e. №25. Номер строки с максимальным средним")
        print("0. Назад")
        choice = input("Выбор: ").lower()

        if choice == "0":
            break
        elif choice == "a":
            column_averages(array)
            while input("0. Назад: ") != "0":
                print("Введите 0.")
        elif choice == "b":
            divide_by_max(array)
            while input("0. Назад: ") != "0":
                print("Введите 0.")
        elif choice == "c":
            swap_rows(array)
            while input("0. Назад: ") != "0":
                print("Введите 0.")
        elif choice == "d":
            row_with_max_sum(array)
            while input("0. Назад: ") != "0":
                print("Введите 0.")
        elif choice == "e":
            row_with_max_average(array)
            while input("0. Назад: ") != "0":
                print("Введите 0.")
        else:
            print("Нет такого пункта.")

def main():
    rows = 0
    columns = 0
    array = []
    print("Практическая работа №4. Вариант 22")

    while True:
        print("\nГлавное меню")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        print("0. Завершить тестовый запуск")
        choice = input("Выбор: ")

        if choice == "1":
            rows, columns = read_size()
            array = []
            print(f"Размер массива: {rows} x {columns}")
        elif choice == "2":
            if rows == 0 or columns == 0:
                print("Сначала задайте размер массива.")
            else:
                new_array = create_array(rows, columns)
                if new_array is not None:
                    array = new_array
        elif choice == "3":
            if array:
                show_array(array)
            else:
                print("Сначала создайте массив.")
        elif choice == "4":
            if array:
                functions_menu(array)
            else:
                print("Сначала создайте массив.")
        elif choice == "5":
            print("Пока не реализовано.")
        elif choice == "0":
            break
        else:
            print("Нет такого пункта.")

if __name__ == "__main__":
    main()
