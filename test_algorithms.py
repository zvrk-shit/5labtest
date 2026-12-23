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
# Статический класс нельзя инстанцировать (аналог static class в C#)
# ======================================================================
class TestStaticClass:
    def test_cannot_instantiate(self):
        with pytest.raises(TypeError):
            Algorithms()
