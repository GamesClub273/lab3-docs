"""Учебный пример для слайда 11. Python 3.8 или новее."""


def refund_amount(price_kopecks: int) -> int:
    """Вернуть 90 % цены в копейках, округляя вниз до целой копейки.

    Аргумент price_kopecks задаёт стоимость билета в целых копейках.
    TypeError означает неверный тип, ValueError – отрицательную цену.
    Функция только вычисляет сумму. Условия возврата проверяет кассовая система.

    >>> refund_amount(150000)
    135000
    >>> refund_amount(101)
    90
    >>> refund_amount(0)
    0
    >>> refund_amount(75000)
    67500
    >>> refund_amount(-1)
    Traceback (most recent call last):
        ...
    ValueError: Цена не может быть отрицательной
    >>> refund_amount(1.5)
    Traceback (most recent call last):
        ...
    TypeError: Укажите цену в целых копейках
    """
    if type(price_kopecks) is not int:
        raise TypeError("Укажите цену в целых копейках")
    if price_kopecks < 0:
        raise ValueError("Цена не может быть отрицательной")
    return price_kopecks * 90 // 100


if __name__ == "__main__":
    print(refund_amount(150000))
