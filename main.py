
import random


# Размеры и данные массива
rows = 0
cols = 0
array = []


def show_menu():
    print("\n========== МЕНЮ ==========")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")
    print("==========================")


def input_size():
    global rows, cols, array

    try:
        rows = int(input("Введите количество строк: "))
        cols = int(input("Введите количество столбцов: "))

        if rows <= 0 or cols <= 0:
            print("Размеры должны быть положительными!")
            rows = 0
            cols = 0
            return

        array = []
        print(f"Размер массива: {rows} x {cols}")

    except ValueError:
        print("Ошибка! Введите целые числа.")
        rows = 0
        cols = 0


def create_array():
    global array

    if rows == 0 or cols == 0:
        print("Сначала задайте размер массива!")
        return

    print("\n1. Заполнить вручную")
    print("2. Заполнить автоматически")
    print("3. Назад")

    choice = input("Выберите способ создания: ")

    if choice == "1":
        array = []

        for i in range(rows):
            row = []
            for j in range(cols):
                while True:
                    try:
                        value = int(input(
                            f"Введите элемент [{i}][{j}]: "
                        ))
                        row.append(value)
                        break
                    except ValueError:
                        print("Введите целое число!")

            array.append(row)

        print("Массив успешно создан!")

    elif choice == "2":
        array = [
            [random.randint(0, 100) for j in range(cols)]
            for i in range(rows)
        ]
        print("Массив заполнен случайными числами!")

    elif choice == "3":
        return

    else:
        print("Неверный пункт меню.")


def show_array():
    if not array:
        print("Массив еще не создан!")
        return

    print("\n====== ВАШ МАССИВ ======")

    for row in array:
        print(*row)

    print("========================")


def execute_functions():
    print("Функции будут добавлены на следующих этапах.")


def main():
    while True:
        show_menu()
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            input_size()

        elif choice == "2":
            create_array()

        elif choice == "3":
            show_array()

        elif choice == "4":
            execute_functions()

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Ошибка! Выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
