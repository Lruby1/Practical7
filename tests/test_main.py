# -*- coding: utf-8 -*-
"""Модульные тесты для main.py (практическая работа №4)."""

import contextlib
import csv
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import main  # noqa: E402


def run_cli(*inputs):
    """Запускает приложение с заданными ответами и возвращает вывод."""
    output = io.StringIO()
    with patch("builtins.input", side_effect=list(inputs)), \
            contextlib.redirect_stdout(output):
        main.MatrixApp().run()
    return output.getvalue()


def make_app(array, rows=None, cols=None):
    """Создаёт приложение с готовым массивом."""
    app = main.MatrixApp()
    app.array = array
    app.rows = len(array) if rows is None else rows
    app.cols = len(array[0]) if cols is None else cols
    return app


def make_empty_app(rows=0, cols=0):
    """Создаёт приложение с заданными размерами и пустым массивом."""
    app = main.MatrixApp()
    app.rows, app.cols = rows, cols
    return app


class GetDiagonalsTests(unittest.TestCase):
    def test_square_matrix(self):
        self.assertEqual(
            main.get_diagonals([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            ([1, 5, 9], [3, 5, 7]),
        )

    def test_single_element(self):
        self.assertEqual(main.get_diagonals([[7]]), ([7], [7]))


class SumAboveMainDiagonalTests(unittest.TestCase):
    def test_square_matrix(self):
        self.assertEqual(
            main.sum_above_main_diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            11,
        )

    def test_rectangular_matrix(self):
        self.assertEqual(
            main.sum_above_main_diagonal([[1, 2, 3, 4], [5, 6, 7, 8]]),
            24,
        )

    def test_single_element(self):
        self.assertEqual(main.sum_above_main_diagonal([[5]]), 0)


class FindMinOfRowMaximaTests(unittest.TestCase):
    def test_returns_minimum_maxima_and_coordinates(self):
        minimum, maxima, coordinates = main.find_min_of_row_maxima(
            [[1, 2, 3], [9, 4, 5], [8, 7, 6]]
        )
        self.assertEqual(minimum, 3)
        self.assertEqual(maxima, [3, 9, 8])
        self.assertEqual(coordinates, (0, 2))

    def test_duplicate_values_give_first_coordinate_only(self):
        minimum, maxima, coordinates = main.find_min_of_row_maxima(
            [[3, 3], [4, 5]]
        )
        self.assertEqual(minimum, 3)
        self.assertEqual(maxima, [3, 5])
        self.assertEqual(coordinates, (0, 0))

    def test_tie_between_rows_gives_first_row(self):
        minimum, maxima, coordinates = main.find_min_of_row_maxima(
            [[5, 1], [1, 5]]
        )
        self.assertEqual(minimum, 5)
        self.assertEqual(maxima, [5, 5])
        self.assertEqual(coordinates, (0, 0))

    def test_negative_values(self):
        minimum, maxima, coordinates = main.find_min_of_row_maxima(
            [[-5, -1], [-3, -4]]
        )
        self.assertEqual(minimum, -3)
        self.assertEqual(maxima, [-1, -3])
        self.assertEqual(coordinates, (1, 0))


class GetRowMaximaTests(unittest.TestCase):
    def test_row_maxima_with_negative_values(self):
        self.assertEqual(main.get_row_maxima([[1, 5, 2], [-3, -1, -7]]), [5, -1])


class ReplaceBelowFirstRowSumTests(unittest.TestCase):
    def test_replaces_elements_below_first_row_sum(self):
        result = main.replace_below_first_row_sum([[1, 2], [3, 4], [0, -5]])
        self.assertEqual(result, [[3, 3], [3, 4], [3, 3]])

    def test_keeps_elements_equal_or_greater_than_sum(self):
        result = main.replace_below_first_row_sum([[2, 3], [5, 4]])
        self.assertEqual(result, [[5, 5], [5, 5]])

    def test_does_not_modify_source_matrix(self):
        source = [[1, 2], [3, 4]]
        main.replace_below_first_row_sum(source)
        self.assertEqual(source, [[1, 2], [3, 4]])


class SumPositiveWithoutZerosTests(unittest.TestCase):
    def test_skips_rows_with_zeros(self):
        self.assertEqual(
            main.sum_positive_without_zeros(
                [[1, -2, 3], [4, 0, 5], [0, -1, -2]]
            ),
            4,
        )

    def test_sums_positive_elements_only(self):
        self.assertEqual(main.sum_positive_without_zeros([[-1, -2], [3, 4]]), 7)

    def test_all_rows_contain_zero(self):
        self.assertEqual(main.sum_positive_without_zeros([[0, 5], [-1, 0]]), 0)


class SaveMatrixToCsvTests(unittest.TestCase):
    def test_saves_matrix_as_csv(self):
        matrix = [[1, 2, 3], [-4, 5, 6]]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "array.csv"
            main.save_matrix_to_csv(matrix, str(path))
            with open(path, encoding="utf-8", newline="") as file:
                rows = [[int(value) for value in row] for row in csv.reader(file)]
        self.assertEqual(rows, matrix)


class InputSizeTests(unittest.TestCase):
    def test_valid_size(self):
        app = main.MatrixApp()
        with patch("builtins.input", side_effect=["2", "3"]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.input_size()
        self.assertEqual((app.rows, app.cols, app.array), (2, 3, []))
        self.assertIn("Размер массива: 2 x 3", out.getvalue())

    def test_non_integer_input_resets_state(self):
        app = make_app([[1]])
        with patch("builtins.input", side_effect=["abc"]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.input_size()
        self.assertEqual((app.rows, app.cols, app.array), (0, 0, []))
        self.assertIn("Ошибка! Введите целые числа.", out.getvalue())

    def test_non_positive_size_resets_state(self):
        app = make_app([[1]])
        with patch("builtins.input", side_effect=["0", "3"]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.input_size()
        self.assertEqual((app.rows, app.cols, app.array), (0, 0, []))
        self.assertIn("Размеры должны быть положительными!", out.getvalue())


class CreateArrayTests(unittest.TestCase):
    def test_manual_fill_with_validation(self):
        app = make_empty_app(rows=1, cols=2)
        with patch("builtins.input", side_effect=["1", "1", "abc", "2"]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.create_array()
        self.assertEqual(app.array, [[1, 2]])
        self.assertIn("Введите целое число!", out.getvalue())
        self.assertIn("Массив успешно создан!", out.getvalue())

    def test_auto_fill(self):
        app = make_empty_app(rows=2, cols=2)
        with patch("builtins.input", return_value="2"), \
                patch("main.random.randint", side_effect=[1, 2, 3, 4]), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.create_array()
        self.assertEqual(app.array, [[1, 2], [3, 4]])
        self.assertIn("Массив заполнен случайными числами!", out.getvalue())

    def test_create_without_size(self):
        app = main.MatrixApp()
        with patch("builtins.input") as mocked_input, \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.create_array()
        mocked_input.assert_not_called()
        self.assertIn("Сначала задайте размер массива!", out.getvalue())

    def test_back_from_create_menu(self):
        app = make_empty_app(rows=2, cols=2)
        with patch("builtins.input", return_value="3"), \
                contextlib.redirect_stdout(io.StringIO()):
            app.create_array()
        self.assertEqual(app.array, [])


class MatrixAppMethodTests(unittest.TestCase):
    def test_show_array(self):
        app = make_app([[1, 2], [3, 4]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.show_array()
        text = out.getvalue()
        self.assertIn("====== ВАШ МАССИВ ======", text)
        self.assertIn("1 2", text)
        self.assertIn("3 4", text)

    def test_show_array_without_array(self):
        app = main.MatrixApp()
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.show_array()
        self.assertIn("Массив еще не создан!", out.getvalue())

    def test_show_diagonals(self):
        app = make_app([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.show_diagonals()
        text = out.getvalue()
        self.assertIn("Главная диагональ: 1 5 9", text)
        self.assertIn("Побочная диагональ: 3 5 7", text)

    def test_diagonals_require_square_matrix(self):
        app = make_app([[1, 2, 3], [4, 5, 6]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.show_diagonals()
        self.assertIn("нужен квадратный массив", out.getvalue())

    def test_functions_without_array(self):
        app = main.MatrixApp()
        methods = (
            app.show_diagonals,
            app.sum_above_diagonal,
            app.find_min_of_row_maxima,
            app.replace_elements,
            app.sum_positive_without_zeros,
        )
        for method in methods:
            with self.subTest(method=method.__name__):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    method()
                self.assertIn("Сначала создайте массив!", out.getvalue())

    def test_sum_above_diagonal_output(self):
        app = make_app([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.sum_above_diagonal()
        self.assertIn(
            "Сумма элементов выше главной диагонали: 11", out.getvalue()
        )

    def test_function_26_prints_single_coordinate(self):
        app = make_app([[3, 3], [4, 5]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.find_min_of_row_maxima()
        text = out.getvalue()
        self.assertIn("Максимальные элементы строк: 3 5", text)
        self.assertIn("Минимум среди них: 3", text)
        self.assertEqual(text.count("Строка: 0, столбец: 0"), 1)
        self.assertNotIn("столбец: 1", text)

    def test_replace_elements_updates_array(self):
        app = make_app([[1, 2], [3, 4]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.replace_elements()
        self.assertEqual(app.array, [[3, 3], [3, 4]])
        text = out.getvalue()
        self.assertIn("Сумма элементов первой строки: 3", text)
        self.assertIn("Элементы заменены!", text)

    def test_sum_positive_without_zeros_output(self):
        app = make_app([[1, -2, 3], [4, 0, 5]])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            app.sum_positive_without_zeros()
        self.assertIn(
            "Сумма положительных элементов в строках без нулей: 4",
            out.getvalue(),
        )

    def test_execute_functions_returns_on_zero(self):
        app = make_app([[1, 2], [3, 4]])
        with patch("builtins.input", side_effect=["0"]), \
                contextlib.redirect_stdout(io.StringIO()):
            app.execute_functions()
        self.assertEqual(app.array, [[1, 2], [3, 4]])


class SaveArrayTests(unittest.TestCase):
    def test_save_array_creates_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "matrix.csv"
            app = make_app([[1, 2], [3, 4]])
            with patch("builtins.input", return_value=str(path)), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                app.save_array()
            self.assertTrue(path.exists())
            with open(path, encoding="utf-8", newline="") as file:
                content = [
                    [int(value) for value in row] for row in csv.reader(file)
                ]
        self.assertEqual(content, [[1, 2], [3, 4]])
        self.assertIn("Массив сохранён в файл:", out.getvalue())

    def test_save_array_without_array(self):
        app = main.MatrixApp()
        with patch("builtins.input") as mocked_input, \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.save_array()
        mocked_input.assert_not_called()
        self.assertIn("Массив еще не создан!", out.getvalue())

    def test_save_array_empty_path(self):
        app = make_app([[1]])
        with patch("builtins.input", return_value="   "), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            app.save_array()
        self.assertIn("Имя файла не может быть пустым!", out.getvalue())

    def test_save_array_reports_os_error(self):
        app = make_app([[1]])
        with tempfile.TemporaryDirectory() as tmp:
            bad_path = Path(tmp) / "missing_dir" / "matrix.csv"
            with patch("builtins.input", return_value=str(bad_path)), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                app.save_array()
        self.assertIn("Не удалось сохранить файл:", out.getvalue())


class MenuTests(unittest.TestCase):
    def test_exit(self):
        output = run_cli("6")
        self.assertIn("Программа завершена.", output)

    def test_menu_choice_with_spaces(self):
        output = run_cli(" 6 ")
        self.assertIn("Программа завершена.", output)

    def test_invalid_choice_shows_error(self):
        output = run_cli("9", "6")
        self.assertIn("Ошибка! Выберите пункт от 1 до 6.", output)


class FullScenarioTests(unittest.TestCase):
    def test_full_scenario(self):
        output = run_cli(
            "1", "3", "3",
            "2", "1",
            "1", "2", "3", "4", "5", "6", "7", "8", "9",
            "3",
            "4", "7", "9", "26", "29", "31", "0",
            "6",
        )
        self.assertIn("Размер массива: 3 x 3", output)
        self.assertIn("Массив успешно создан!", output)
        self.assertIn("Главная диагональ: 1 5 9", output)
        self.assertIn("Побочная диагональ: 3 5 7", output)
        self.assertIn("Сумма элементов выше главной диагонали: 11", output)
        self.assertIn("Максимальные элементы строк: 3 6 9", output)
        self.assertIn("Минимум среди них: 3", output)
        self.assertIn("Строка: 0, столбец: 2", output)
        self.assertIn("Сумма элементов первой строки: 6", output)
        self.assertIn("Элементы заменены!", output)
        self.assertIn(
            "Сумма положительных элементов в строках без нулей: 60", output
        )
        self.assertIn("Программа завершена.", output)


if __name__ == "__main__":
    unittest.main()
