"""Практическая работа №4. Работа с двумерными массивами.

Консольная программа для создания и обработки двумерных массивов (матриц).
"""

from __future__ import annotations

import csv
import random

Matrix = list[list[int]]


def get_diagonals(matrix: Matrix) -> tuple[list[int], list[int]]:
    """Возвращает главную и побочную диагонали квадратной матрицы."""
    size = len(matrix)
    main_diagonal = [matrix[i][i] for i in range(size)]
    secondary_diagonal = [matrix[i][size - 1 - i] for i in range(size)]
    return main_diagonal, secondary_diagonal


def sum_above_main_diagonal(matrix: Matrix) -> int:
    """Возвращает сумму элементов, расположенных выше главной диагонали."""
    total = 0
    for i, row in enumerate(matrix):
        for j in range(i + 1, len(row)):
            total += row[j]
    return total


def get_row_maxima(matrix: Matrix) -> list[int]:
    """Возвращает максимальные элементы каждой строки."""
    return [max(row) for row in matrix]


def find_min_of_row_maxima(
    matrix: Matrix,
) -> tuple[int, list[int], tuple[int, int]]:
    """Находит минимум среди максимальных элементов строк.

    Возвращает минимум, список максимумов строк и координаты первого
    элемента, равного этому минимуму и являющегося максимумом своей строки.
    """
    row_maxima = get_row_maxima(matrix)
    minimum = min(row_maxima)
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value == minimum and value == row_maxima[i]:
                return minimum, row_maxima, (i, j)
    raise ValueError("Матрица не должна быть пустой")


def replace_below_first_row_sum(matrix: Matrix) -> Matrix:
    """Заменяет элементы, меньшие суммы первой строки, на эту сумму.

    Исходная матрица не изменяется: возвращается новая матрица.
    """
    first_row_sum = sum(matrix[0])
    return [
        [first_row_sum if value < first_row_sum else value for value in row]
        for row in matrix
    ]


def sum_positive_without_zeros(matrix: Matrix) -> int:
    """Суммирует положительные элементы строк, в которых нет нулей."""
    total = 0
    for row in matrix:
        if 0 not in row:
            total += sum(value for value in row if value > 0)
    return total


def save_matrix_to_csv(matrix: Matrix, path: str) -> None:
    """Сохраняет матрицу в CSV-файл (разделитель — запятая)."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)


class MatrixApp:
    """Консольное приложение для работы с двумерным массивом."""

    def __init__(self) -> None:
        self.rows = 0
        self.cols = 0
        self.array: Matrix = []

    def _reset(self) -> None:
        """Сбрасывает размеры и содержимое массива."""
        self.rows = 0
        self.cols = 0
        self.array = []

    def show_menu(self) -> None:
        print("\n========== МЕНЮ ==========")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Сохранение массива в CSV-файл")
        print("6. Выход")
        print("==========================")

    def input_size(self) -> None:
        try:
            rows = int(input("Введите количество строк: "))
            cols = int(input("Введите количество столбцов: "))
        except ValueError:
            print("Ошибка! Введите целые числа.")
            self._reset()
            return

        if rows <= 0 or cols <= 0:
            print("Размеры должны быть положительными!")
            self._reset()
            return

        self.rows = rows
        self.cols = cols
        self.array = []
        print(f"Размер массива: {rows} x {cols}")

    def _read_array_manually(self) -> Matrix:
        """Считывает элементы матрицы с клавиатуры."""
        matrix = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                while True:
                    try:
                        value = int(input(f"Введите элемент [{i}][{j}]: "))
                        row.append(value)
                        break
                    except ValueError:
                        print("Введите целое число!")
            matrix.append(row)
        return matrix

    def create_array(self) -> None:
        if self.rows == 0 or self.cols == 0:
            print("Сначала задайте размер массива!")
            return

        print("\n1. Заполнить вручную")
        print("2. Заполнить автоматически")
        print("3. Назад")

        choice = input("Выберите способ создания: ").strip()

        if choice == "1":
            self.array = self._read_array_manually()
            print("Массив успешно создан!")
        elif choice == "2":
            self.array = [
                [random.randint(0, 100) for _ in range(self.cols)]
                for _ in range(self.rows)
            ]
            print("Массив заполнен случайными числами!")
        elif choice == "3":
            return
        else:
            print("Неверный пункт меню.")

    def show_array(self) -> None:
        if not self.array:
            print("Массив еще не создан!")
            return

        print("\n====== ВАШ МАССИВ ======")
        for row in self.array:
            print(*row)
        print("========================")

    # Сохранение массива в CSV-файл
    def save_array(self) -> None:
        if not self.array:
            print("Массив еще не создан!")
            return

        path = input("Введите имя файла для сохранения: ").strip()
        if not path:
            print("Имя файла не может быть пустым!")
            return

        try:
            save_matrix_to_csv(self.array, path)
        except OSError as error:
            print(f"Не удалось сохранить файл: {error}")
            return

        print(f"Массив сохранён в файл: {path}")

    # Функция 7: главная и побочная диагонали
    def show_diagonals(self) -> None:
        if not self.array:
            print("Сначала создайте массив!")
            return

        if self.rows != self.cols:
            print("Для вывода диагоналей нужен квадратный массив!")
            return

        main_diagonal, secondary_diagonal = get_diagonals(self.array)
        print("Главная диагональ:", *main_diagonal)
        print("Побочная диагональ:", *secondary_diagonal)

    # Функция 9: сумма элементов выше главной диагонали
    def sum_above_diagonal(self) -> None:
        if not self.array:
            print("Сначала создайте массив!")
            return

        total = sum_above_main_diagonal(self.array)
        print("Сумма элементов выше главной диагонали:", total)

    # Функция 26: минимум среди максимальных элементов строк
    def find_min_of_row_maxima(self) -> None:
        if not self.array:
            print("Сначала создайте массив!")
            return

        minimum, row_maxima, (row_index, column_index) = (
            find_min_of_row_maxima(self.array)
        )

        print("Максимальные элементы строк:", *row_maxima)
        print("Минимум среди них:", minimum)

        print("Координаты элемента:")
        print(f"Строка: {row_index}, столбец: {column_index}")

    # Функция 29: замена элементов, меньших суммы первой строки
    def replace_elements(self) -> None:
        if not self.array:
            print("Сначала создайте массив!")
            return

        first_row_sum = sum(self.array[0])
        print("Сумма элементов первой строки:", first_row_sum)

        self.array = replace_below_first_row_sum(self.array)

        print("Элементы заменены!")
        self.show_array()

    # Функция 31: сумма положительных элементов в строках без нулей
    def sum_positive_without_zeros(self) -> None:
        if not self.array:
            print("Сначала создайте массив!")
            return

        total = sum_positive_without_zeros(self.array)
        print("Сумма положительных элементов в строках без нулей:", total)

    def execute_functions(self) -> None:
        if not self.array:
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

            choice = input("Выберите функцию: ").strip()

            if choice == "7":
                self.show_diagonals()
            elif choice == "9":
                self.sum_above_diagonal()
            elif choice == "26":
                self.find_min_of_row_maxima()
            elif choice == "29":
                self.replace_elements()
            elif choice == "31":
                self.sum_positive_without_zeros()
            elif choice == "0":
                break
            else:
                print("Неверный пункт меню.")

    def run(self) -> None:
        while True:
            self.show_menu()
            choice = input("Выберите пункт меню: ").strip()

            if choice == "1":
                self.input_size()
            elif choice == "2":
                self.create_array()
            elif choice == "3":
                self.show_array()
            elif choice == "4":
                self.execute_functions()
            elif choice == "5":
                self.save_array()
            elif choice == "6":
                print("Программа завершена.")
                break
            else:
                print("Ошибка! Выберите пункт от 1 до 6.")


def main() -> None:
    """Точка входа программы."""
    MatrixApp().run()


if __name__ == "__main__":
    main()
