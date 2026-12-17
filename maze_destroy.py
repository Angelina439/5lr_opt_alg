import random  # Для случайного выбора клетки.


# Функция разрушения найденного пути.
def destroy_path(doors, path):

    # Исключаем старт и финиш.
    candidates = path[1:-1]

    # Проверяем, есть ли клетки для блокировки.
    if not candidates:
        return None

    # Выбираем случайную клетку маршрута.
    blocked = random.choice(candidates)

    # Перебираем соседей заблокированной клетки.
    for neighbor in doors[blocked]:

        # Удаляем возможность попасть в неё.
        doors[neighbor].remove(blocked)

    # Закрываем все выходы из самой клетки.
    doors[blocked] = []

    # Возвращаем адрес заблокированной клетки.
    return blocked