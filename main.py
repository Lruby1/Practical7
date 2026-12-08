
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
            array = []
            return

        array = []
        print(f"Размер массива: {rows} x {cols}")

    except ValueError:
        print("Ошибка! Введите целые числа.")
        rows = 0
        cols = 0
        array = []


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


# Функция 7: главная и побочная диагонали
def show_diagonals():
    if not array:
        print("Сначала создайте массив!")
        return

    if rows != cols:
        print("Для вывода диагоналей нужен квадратный массив!")
        return

    main_diagonal = []
    secondary_diagonal = []

    for i in range(rows):
        main_diagonal.append(array[i][i])
        secondary_diagonal.append(array[i][cols - 1 - i])

    print("Главная диагональ:", *main_diagonal)
    print("Побочная диагональ:", *secondary_diagonal)


# Функция 9: сумма элементов выше главной диагонали
def sum_above_diagonal():
    if not array:
        print("Сначала создайте массив!")
        return

    total = 0

    for i in range(rows):
        for j in range(cols):
            if j > i:
                total += array[i][j]

    print("Сумма элементов выше главной диагонали:", total)


# Функция 26: минимум среди максимальных элементов строк
def find_min_of_row_maxima():
    if not array:
        print("Сначала создайте массив!")
        return

    row_maxima = [max(row) for row in array]
    minimum = min(row_maxima)

    print("Максимальные элементы строк:", *row_maxima)
    print("Минимум среди них:", minimum)

    print("Координаты элемента:")

    for i in range(rows):
        for j in range(cols):
            if array[i][j] == minimum and array[i][j] == max(array[i]):
                print(f"Строка: {i}, столбец: {j}")


# Функция 29: замена элементов, меньших суммы первой строки
def replace_elements():
    if not array:
        print("Сначала создайте массив!")
        return

    first_row_sum = sum(array[0])

    print("Сумма элементов первой строки:", first_row_sum)

    for i in range(rows):
        for j in range(cols):
            if array[i][j] < first_row_sum:
                array[i][j] = first_row_sum

    print("Элементы заменены!")
    show_array()


# Функция 31: сумма положительных элементов
# в строках, не содержащих нулей
def sum_positive_without_zeros():
    if not array:
        print("Сначала создайте массив!")
        return

    total = 0

    for row in array:
        if 0 not in row:
            for element in row:
                if element > 0:
                    total += element

    print(
        "Сумма положительных элементов в строках без нулей:",
        total
    )


def execute_functions():
    if not array:
        print("Сначала создайте массив!")
        return

    while True:
        print("\n====== ФУНКЦИИ ======")
        print("7. Главная и побочная диагонали")
        print("9. Сумма выше главной диагонали")
        print("26. Минимум среди максимумов строк")
        print("29. Замена элементов, меньших суммы первой строки")
        print("31. Сумма положительных элементов в строках без нулей")
        print("0. Назад")

        choice = input("Выберите функцию: ")

        if choice == "7":
            show_diagonals()

        elif choice == "9":
            sum_above_diagonal()

        elif choice == "26":
            find_min_of_row_maxima()

        elif choice == "29":
            replace_elements()

        elif choice == "31":
            sum_positive_without_zeros()

        elif choice == "0":
            break

        else:
            print("Неверный пункт меню.")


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
