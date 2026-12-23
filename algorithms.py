"""
Модуль с восемью алгоритмическими функциями.

Аналог статического класса из C# в Python: класс ``Algorithms`` содержит
только методы с декоратором ``@staticmethod`` и запрещает создание
экземпляров (конструктор выбрасывает ``TypeError``).

Общие правила для всех методов:
* недопустимый ТИП аргумента  -> ``TypeError``;
* недопустимое ЗНАЧЕНИЕ       -> ``ValueError``;
* ``bool`` не считается целым числом (хотя в Python ``bool`` - подкласс
  ``int``), поэтому ``True``/``False`` как число отклоняются.
"""


class Algorithms:
    """Статический класс (создание экземпляров запрещено)."""

    def __init__(self):
        raise TypeError("Algorithms - статический класс, экземпляры запрещены")

    # ------------------------------------------------------------------
    # 1.1. Сортировка массива целых чисел (пузырьковая сортировка)
    # ------------------------------------------------------------------
    @staticmethod
    def sort_array(array):
        """
        Вернуть новый список, отсортированный по возрастанию.

        Исходный список не изменяется. Алгоритм - пузырьковая сортировка
        с ранней остановкой, если за проход не было обменов: O(n^2) в
        худшем случае, O(n) на уже отсортированных данных.
        """
        if not isinstance(array, list):
            raise TypeError("array должен быть списком (list) целых чисел")
        for item in array:
            if isinstance(item, bool) or not isinstance(item, int):
                raise TypeError("все элементы массива должны быть целыми числами")

        result = list(array)
        n = len(result)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if result[j] > result[j + 1]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break
        return result

    # ------------------------------------------------------------------
    # 1.2. Проверка строки на палиндром
    # ------------------------------------------------------------------
    @staticmethod
    def is_palindrome(text):
        """
        Проверить, является ли строка палиндромом.

        Сравнение без учёта регистра и без учёта символов, не являющихся
        буквами или цифрами (пробелы, знаки препинания игнорируются).
        Пустая строка считается палиндромом.
        """
        if not isinstance(text, str):
            raise TypeError("text должен быть строкой (str)")
        cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
        return cleaned == cleaned[::-1]

    # ------------------------------------------------------------------
    # 1.3. Факториал целого числа
    # ------------------------------------------------------------------
    @staticmethod
    def factorial(n):
        """Вернуть n! для n >= 0. По определению 0! = 1."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n должно быть целым числом (int)")
        if n < 0:
            raise ValueError("факториал не определён для отрицательных чисел")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    # ------------------------------------------------------------------
    # 1.4. Число Фибоначчи на указанной позиции
    # ------------------------------------------------------------------
    @staticmethod
    def fibonacci(n):
        """
        Вернуть число Фибоначчи F(n), где F(0) = 0, F(1) = 1,
        F(n) = F(n-1) + F(n-2). Итеративный алгоритм, O(n) времени.
        """
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n должно быть целым числом (int)")
        if n < 0:
            raise ValueError("позиция не может быть отрицательной")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a

    # ------------------------------------------------------------------
    # 1.5. Поиск подстроки в строке (наивный алгоритм)
    # ------------------------------------------------------------------
    @staticmethod
    def find_substring(text, pattern):
        """
        Вернуть индекс первого вхождения pattern в text или -1,
        если вхождения нет. Пустой образец находится в позиции 0
        (как ``str.find`` в Python и ``IndexOf`` в C#).
        """
        if not isinstance(text, str) or not isinstance(pattern, str):
            raise TypeError("text и pattern должны быть строками (str)")
        n, m = len(text), len(pattern)
        if m == 0:
            return 0
        if m > n:
            return -1
        for i in range(n - m + 1):
            j = 0
            while j < m and text[i + j] == pattern[j]:
                j += 1
            if j == m:
                return i
        return -1

    # ------------------------------------------------------------------
    # 1.6. Проверка числа на простоту
    # ------------------------------------------------------------------
    @staticmethod
    def is_prime(n):
        """
        Проверить, является ли целое число простым.

        Перебираются только нечётные делители до sqrt(n): O(sqrt(n)).
        Числа меньше 2 простыми не являются.
        """
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n должно быть целым числом (int)")
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        divisor = 3
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 2
        return True

    # ------------------------------------------------------------------
    # 1.7. Разворот цифр 32-битного целого числа
    # ------------------------------------------------------------------
    @staticmethod
    def reverse_integer(x):
        """
        Вернуть 32-битное целое x с цифрами в обратном порядке.

        Примеры: 123 -> 321, -120 -> -21. Если развёрнутое число выходит
        за пределы signed 32 bit [-2**31, 2**31 - 1], возвращается 0.
        Если само x не помещается в 32 бита - это нарушение контракта
        метода, выбрасывается ``ValueError``.
        """
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError("x должно быть целым числом (int)")
        int_min, int_max = -(2 ** 31), 2 ** 31 - 1
        if x < int_min or x > int_max:
            raise ValueError("x должно быть 32-битным целым числом")
        sign = -1 if x < 0 else 1
        number = abs(x)
        reversed_number = 0
        while number != 0:
            reversed_number = reversed_number * 10 + number % 10
            number //= 10
        result = sign * reversed_number
        if result < int_min or result > int_max:
            return 0
        return result

    # ------------------------------------------------------------------
    # 1.8. Целое число в римской системе счисления
    # ------------------------------------------------------------------
    @staticmethod
    def int_to_roman(x):
        """
        Вернуть римскую запись числа x. Поддерживается классический
        диапазон римских чисел: от 1 до 3999 включительно.
        """
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError("x должно быть целым числом (int)")
        if x < 1 or x > 3999:
            raise ValueError("римская запись определена для чисел от 1 до 3999")
        table = (
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
        )
        parts = []
        number = x
        for value, symbol in table:
            while number >= value:
                parts.append(symbol)
                number -= value
        return "".join(parts)
