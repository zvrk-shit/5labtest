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
