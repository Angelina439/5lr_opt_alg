from heapq import heappush, heappop  # Очередь с приоритетом.


# Манхэттенское расстояние.
def manhattan(cell, finish):

    row, col = cell
    finish_row, finish_col = finish

    rows_left = abs(finish_row - row)
    cols_left = abs(finish_col - col)

    return rows_left + cols_left


# Алгоритм A*.
def astar(doors, start, finish):

    parent = {start: None}  # Откуда пришли.

    search_order = []  # Порядок исследования клеток.

    distance = {start: 0}  # Пройденные расстояния.

    queue = []  # Очередь с приоритетом.

    # Добавляем стартовую клетку.
    heappush(queue, (manhattan(start, finish), 0, start))

    while queue:

        # Получаем клетку с минимальным приоритетом.
        priority, steps, current = heappop(queue)

        # Пропускаем устаревшие записи.
        if steps != distance[current]:
            continue

        # Запоминаем проверенную клетку.
        search_order.append(current)

        # Проверяем достижение финиша.
        if current == finish:
            break

        # Перебираем доступных соседей.
        for neighbor in doors[current]:

            new_steps = steps + 1

            # Проверяем, нашли ли более короткий путь.
            if neighbor not in distance or new_steps < distance[neighbor]:

                distance[neighbor] = new_steps

                parent[neighbor] = current

                # Вычисляем приоритет f = g + h.
                priority = new_steps + manhattan(neighbor, finish)

                heappush(queue, (priority, new_steps, neighbor))

    return parent, search_order