import random  # Для случайного изменения лабиринта.

from maze_algorithms import astar  # Подключаем наш A*.


# Оцениваем сложность лабиринта.
def evaluate(doors, start, finish):

    # Запускаем A*.
    parent, search_order = astar(doors, start, finish)

    # Возвращаем количество исследованных клеток.
    return len(search_order)


# Создаём изменённую копию лабиринта.
def mutate(doors, size, rng):

    # Копируем словарь вместе со списками соседей.
    new_doors = {
        cell: neighbors.copy()
        for cell, neighbors in doors.items()
    }

    # Ищем закрытую дверь между соседними клетками.
    while True:

        row = rng.randrange(size)
        col = rng.randrange(size)

        first = (row, col)

        # Выбираем направление вправо или вниз.
        dr, dc = rng.choice([(0, 1), (1, 0)])

        second = (row + dr, col + dc)

        # Проверяем границы и наличие стены.
        if second in new_doors and second not in new_doors[first]:
            break

    # Ищем существующий путь между двумя клетками.
    parent, _ = astar(new_doors, first, second)

    # Собираем двери этого пути.
    old_edges = []

    current = second

    while current != first:

        previous = parent[current]

        old_edges.append((previous, current))

        current = previous

    # Открываем новую дверь.
    new_doors[first].append(second)
    new_doors[second].append(first)

    # Выбираем старую дверь для удаления.
    a, b = rng.choice(old_edges)

    # Закрываем её в обе стороны.
    new_doors[a].remove(b)
    new_doors[b].remove(a)

    # Возвращаем изменённый лабиринт.
    return new_doors


# Оптимизационный алгоритм восхождения на холм.
def optimize_maze(doors, size, start, finish, seed, iterations=100):

    # Генератор случайных чисел.
    rng = random.Random(seed)

    # Исходный лабиринт пока считаем лучшим.
    best_doors = doors

    # Оцениваем его сложность.
    best_score = evaluate(best_doors, start, finish)

    initial_score = best_score

    print("Начальная сложность:", best_score)

    # Выполняем заданное количество итераций.
    for i in range(iterations):

        # Немного изменяем лучший лабиринт.
        candidate = mutate(best_doors, size, rng)

        # Запускаем A* на изменённом лабиринте.
        score = evaluate(candidate, start, finish)

        # Если лабиринт стал сложнее.
        if score > best_score:

            # Запоминаем улучшенный вариант.
            best_doors = candidate

            best_score = score

            print("Итерация", i + 1, "— сложность:", best_score)

        # Если A* уже исследует всё поле.
        if best_score == size * size:
            break

    print("Сложность до оптимизации:", initial_score)
    print("Сложность после оптимизации:", best_score)
    print("Прирост:", best_score - initial_score)

    # Восстанавливаем список проходов для анимации.
    passages = []

    for cell, neighbors in best_doors.items():

        for neighbor in neighbors:

            # Записываем каждую дверь только один раз.
            if cell < neighbor:
                passages.append((cell, neighbor))

    return passages, best_doors