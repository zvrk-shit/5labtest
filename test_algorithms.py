"""
Модульные тесты для статического класса Algorithms (фреймворк pytest).

Для каждого из 8 методов написано минимум 4 теста (с учётом
параметризации - значительно больше): позитивные, негативные,
граничные случаи и проверка обработки ошибок.
Запуск:  python -m pytest -v
"""

import pytest

from algorithms import Algorithms


# ======================================================================
# 1.1. sort_array
# ======================================================================
class TestSortArray:
    @pytest.mark.parametrize("given, expected", [
        ([5, 2, 9, 1, 5], [1, 2, 5, 5, 9]),          # обычный + дубликаты
        ([1, 2, 3, 4], [1, 2, 3, 4]),                 # уже отсортирован
        ([4, 3, 2, 1], [1, 2, 3, 4]),                 # обратный порядок
        ([-3, 0, -10, 7, 7], [-10, -3, 0, 7, 7]),     # отрицательные числа
        ([42], [42]),                                 # один элемент
    ])
    def test_sorting(self, given, expected):
        assert Algorithms.sort_array(given) == expected

    def test_empty_list(self):
        assert Algorithms.sort_array([]) == []

    def test_original_list_not_modified(self):
        given = [3, 1, 2]
        Algorithms.sort_array(given)
        assert given == [3, 1, 2]

    @pytest.mark.parametrize("bad", [None, "321", (3, 2, 1), 123, {1: 2}])
    def test_not_a_list_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.sort_array(bad)

    @pytest.mark.parametrize("bad", [[1, "2", 3], [1.5, 2], [True, 2], [None]])
    def test_non_int_element_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.sort_array(bad)


# ======================================================================
# 1.2. is_palindrome
# ======================================================================
class TestIsPalindrome:
    @pytest.mark.parametrize("text", [
        "racecar",
        "Racecar",                         # без учёта регистра
        "А роза упала на лапу Азора",      # русский палиндром с пробелами
        "No 'x' in Nixon",                 # знаки препинания игнорируются
        "12321",                           # цифры
        "a",                               # один символ
        "",                                # пустая строка
    ])
    def test_palindromes(self, text):
        assert Algorithms.is_palindrome(text) is True

    @pytest.mark.parametrize("text", ["hello", "ab", "123", "Python"])
    def test_not_palindromes(self, text):
        assert Algorithms.is_palindrome(text) is False

    @pytest.mark.parametrize("bad", [None, 12321, ["a", "b", "a"], True])
    def test_non_string_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.is_palindrome(bad)


# ======================================================================
# 1.3. factorial
# ======================================================================
class TestFactorial:
    @pytest.mark.parametrize("n, expected", [
        (0, 1), (1, 1), (2, 2), (5, 120), (10, 3628800),
        (20, 2432902008176640000),
    ])
    def test_values(self, n, expected):
        assert Algorithms.factorial(n) == expected

    @pytest.mark.parametrize("n", [-1, -100])
    def test_negative_raises_value_error(self, n):
        with pytest.raises(ValueError):
            Algorithms.factorial(n)

    @pytest.mark.parametrize("bad", [5.0, "5", None, True, [5]])
    def test_non_int_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.factorial(bad)


# ======================================================================
# 1.4. fibonacci
# ======================================================================
class TestFibonacci:
    @pytest.mark.parametrize("n, expected", [
        (0, 0), (1, 1), (2, 1), (3, 2), (6, 8),
        (10, 55), (15, 610), (20, 6765),
    ])
    def test_values(self, n, expected):
        assert Algorithms.fibonacci(n) == expected

    def test_negative_raises_value_error(self):
        with pytest.raises(ValueError):
            Algorithms.fibonacci(-1)

    @pytest.mark.parametrize("bad", [2.5, "10", None, False])
    def test_non_int_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.fibonacci(bad)


# ======================================================================
# 1.5. find_substring
# ======================================================================
class TestFindSubstring:
    @pytest.mark.parametrize("text, pattern, expected", [
        ("hello world", "world", 6),       # вхождение в конце
        ("hello", "hello", 0),             # вся строка
        ("hello", "lo", 3),
        ("hello", "", 0),                  # пустой образец
        ("", "", 0),                       # обе пустые
        ("aaaa", "aa", 0),                 # первое из нескольких
        ("ababc", "abc", 2),               # после частичного совпадения
        ("hello", "xyz", -1),              # нет вхождения
        ("", "a", -1),                     # образец длиннее строки
        ("abc", "abcd", -1),               # образец длиннее (частичное совпадение)
    ])
    def test_search(self, text, pattern, expected):
        assert Algorithms.find_substring(text, pattern) == expected

    @pytest.mark.parametrize("text, pattern", [
        (None, "a"), ("abc", None), (123, "1"), ("abc", 1),
    ])
    def test_non_string_raises_type_error(self, text, pattern):
        with pytest.raises(TypeError):
            Algorithms.find_substring(text, pattern)


# ======================================================================
# 1.6. is_prime
# ======================================================================
class TestIsPrime:
    @pytest.mark.parametrize("n", [2, 3, 5, 29, 97, 7919])
    def test_primes(self, n):
        assert Algorithms.is_prime(n) is True

    @pytest.mark.parametrize("n", [
        0, 1, -7,                          # меньше двух
        4, 100,                            # чётные составные
        9, 25, 49, 91,                     # нечётные составные
    ])
    def test_not_primes(self, n):
        assert Algorithms.is_prime(n) is False

    @pytest.mark.parametrize("bad", [7.0, "7", None, True])
    def test_non_int_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.is_prime(bad)


# ======================================================================
# 1.7. reverse_integer
# ======================================================================
class TestReverseInteger:
    @pytest.mark.parametrize("x, expected", [
        (123, 321),
        (-123, -321),
        (-120, -21),                       # пример из задания
        (120, 21),                         # ноль в конце отбрасывается
        (100, 1),
        (0, 0),
        (7, 7),
        (-7, -7),
        (1463847412, 2147483641),          # помещается в 32 бита (граница)
    ])
    def test_values(self, x, expected):
        assert Algorithms.reverse_integer(x) == expected

    @pytest.mark.parametrize("x", [
        1534236469,                        # разворот: 9646324351 - переполнение
        -1534236469,
        2147483647,                        # разворот: 7463847412 - переполнение
        -2147483648,                       # разворот по модулю - переполнение
    ])
    def test_overflow_returns_zero(self, x):
        assert Algorithms.reverse_integer(x) == 0

    @pytest.mark.parametrize("x", [2147483648, -2147483649])
    def test_input_out_of_32bit_raises_value_error(self, x):
        with pytest.raises(ValueError):
            Algorithms.reverse_integer(x)

    @pytest.mark.parametrize("bad", ["123", 12.3, None, True])
    def test_non_int_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.reverse_integer(bad)


# ======================================================================
# 1.8. int_to_roman
# ======================================================================
class TestIntToRoman:
    @pytest.mark.parametrize("x, expected", [
        (1, "I"), (3, "III"), (4, "IV"), (9, "IX"), (14, "XIV"),
        (40, "XL"), (58, "LVIII"), (90, "XC"), (400, "CD"),
        (444, "CDXLIV"), (900, "CM"), (1994, "MCMXCIV"),
        (2024, "MMXXIV"), (3999, "MMMCMXCIX"),
    ])
    def test_values(self, x, expected):
        assert Algorithms.int_to_roman(x) == expected

    @pytest.mark.parametrize("x", [0, -5, 4000])
    def test_out_of_range_raises_value_error(self, x):
        with pytest.raises(ValueError):
            Algorithms.int_to_roman(x)

    @pytest.mark.parametrize("bad", ["X", 3.5, None, True])
    def test_non_int_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            Algorithms.int_to_roman(bad)


# ======================================================================
# Статический класс нельзя инстанцировать (аналог static class в C#)
# ======================================================================
class TestStaticClass:
    def test_cannot_instantiate(self):
        with pytest.raises(TypeError):
            Algorithms()
