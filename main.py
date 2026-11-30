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

def main():
    rows = 0
    columns = 0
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
            print(f"Размер массива: {rows} x {columns}")
        elif choice == "2":
            print("Пока не реализовано.")
        elif choice == "3":
            print("Пока не реализовано.")
        elif choice == "4":
            print("Пока не реализовано.")
        elif choice == "5":
            print("Пока не реализовано.")
        elif choice == "0":
            break
        else:
            print("Нет такого пункта.")

if __name__ == "__main__":
    main()
