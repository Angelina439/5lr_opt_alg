# Открываем одну дверь между двумя соседними клетками.
def open_door(passages, first, second):
    # Дверь могла быть записана как (первая, вторая) или как (вторая, первая).
    if (first, second) not in passages and (second, first) not in passages:
        passages.append((first, second))  # Добавляем дверь, если обе записи отсутствуют.


# Добавляем в готовый лабиринт несколько маршрутов между клетками.
def add_multiple_paths(passages, size):
    # По очереди берём каждую строку поля.
    for row in range(size):
        # В этой строке берём все столбцы до предпоследнего включительно.
        for col in range(size - 1):
            # Открываем дверь из текущей клетки в соседнюю справа.
            open_door(passages, (row, col), (row, col + 1))

    # Теперь берём все строки до предпоследней включительно.
    for row in range(size - 1):
        # На левом краю (столбец 0) открываем дверь на одну клетку вниз.
        open_door(passages, (row, 0), (row + 1, 0))

        # На правом краю (последний столбец) тоже открываем дверь вниз.
        open_door(passages, (row, size - 1), (row + 1, size - 1))


# Режим 3. Создаём лабиринт-ловушку в форме змейки.
def create_trap(size):

    passages = []  # Создаём пустой список проходов.

    for row in range(size):  # Перебираем все строки лабиринта.

        # Открываем горизонтальные проходы внутри строки.
        for col in range(size - 1):

            first = (row, col)  # Текущая клетка.

            second = (row, col + 1)  # Клетка справа.

            passages.append((first, second))  # Открываем дверь.

        # Проверяем, есть ли под нами следующая строка.
        if row < size - 1:

            # Если номер строки чётный.
            if row % 2 == 0:

                col = size - 1  # Спускаемся справа.

            else:

                col = 0  # Спускаемся слева.

            first = (row, col)  # Клетка текущей строки.

            second = (row + 1, col)  # Клетка под ней.

            passages.append((first, second))  # Открываем дверь вниз.

    return passages  # Возвращаем готовый список проходов.