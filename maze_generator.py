import random  # Для случайного выбора соседней клетки.

# Подключаем наши дополнительные режимы.
from maze_modes import add_multiple_paths, create_trap


# Функция генерации лабиринта.
def generate_maze(size, seed, mode):

    rng = random.Random(seed)  # Создаём генератор случайных чисел.

    # Возможные направления движения.
    directions = [
        (-1, 0),  # Вверх.
        (1, 0),   # Вниз.
        (0, -1),  # Влево.
        (0, 1)    # Вправо.
    ]

    # Если выбран режим ловушки.
    if mode == 3:

        passages = create_trap(size)  # Создаём змейку.

    else:

        # Начальная клетка генератора DFS.
        generation_start = (0, 0)

        visited = {generation_start}  # Посещённые клетки.

        stack = [generation_start]  # Стек для возврата назад.

        passages = []  # Список открытых дверей.

        while stack:  # Пока стек не пуст.

            current = stack[-1]  # Текущая клетка.

            row, col = current  # Получаем её координаты.

            neighbors = []  # Список доступных соседей.

            for dr, dc in directions:

                new_row = row + dr  # Строка соседа.
                new_col = col + dc  # Столбец соседа.

                # Проверяем границы лабиринта.
                if 0 <= new_row < size and 0 <= new_col < size:

                    cell = (new_row, new_col)  # Адрес соседа.

                    if cell not in visited:

                        neighbors.append(cell)  # Добавляем соседа.

            # Если есть непосещённые соседи.
            if neighbors:

                next_cell = rng.choice(neighbors)

                passages.append((current, next_cell))

                visited.add(next_cell)

                stack.append(next_cell)

            else:

                stack.pop()  # Возвращаемся назад.

        # Если выбран режим с несколькими путями.
        if mode == 2:

            add_multiple_paths(passages, size)

    # Создаём словарь доступных соседей.
    doors = {}

    # Создаём пустой список соседей для каждой клетки.
    for row in range(size):

        for col in range(size):

            doors[(row, col)] = []

    # Заполняем словарь открытыми дверями.
    for first, second in passages:

        doors[first].append(second)  # Проход туда.

        doors[second].append(first)  # Проход обратно.

    # Возвращаем результаты генерации.
    return passages, doors