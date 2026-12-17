import tkinter as tk  # Библиотека для создания окна.
from collections import deque  # Очередь для BFS.
from time import perf_counter  # Таймер для измерения времени.
from maze_algorithms import astar

# Подключаем наши файлы.
from maze_generator import generate_maze  # Генерация лабиринта.
from maze_settings import get_settings  # Окно настроек.
from maze_destroy import destroy_path
from maze_optimization import optimize_maze


# Получаем настройки из графического окна.
settings = get_settings()

# Проверяем, не закрыл ли пользователь окно крестиком.
if settings is None:
    raise SystemExit

# Разбираем полученные настройки.
mode, size, seed, start, finish = settings




# Вызываем генератор и получаем два результата.
# Если выбран режим оптимизации.
if mode == 4:

    # Сначала создаём обычный лабиринт DFS.
    passages, doors = generate_maze(size, seed, 1)

    # Затем оптимизируем его для A*.
    passages, doors = optimize_maze(
        doors,
        size,
        start,
        finish,
        seed,
        iterations=100
    )

else:

    # Генерируем один из трёх обычных режимов.
    passages, doors = generate_maze(size, seed, mode)

# Выводим информацию в терминал.
print("Выбранный режим:", mode)
print("Зерно генерации:", seed)
print("Старт:", start)
print("Финиш:", finish)
print("Количество клеток:", len(doors))
print("Открыто проходов:", len(passages))
print("Первый открытый проход:", passages[0])





# 2. Ищем выход с помощью BFS.

def solve(algorithm):
# Выполняем выбранный поиск и готовим результат для рисования.

    search_started = perf_counter()  # Включаем таймер перед запуском поиска.

    if algorithm == "BFS":
        queue = deque([start])  # Обычная очередь BFS.
        parent = {start: None}
        search_order = []

        while queue:
            current = queue.popleft()     # Берём первую клетку в очереди.
            search_order.append(current)  # Запоминаем её для анимации.

            if current == finish:
                break

            for neighbor in doors[current]:
                if neighbor not in parent:
                    parent[neighbor] = current
                    queue.append(neighbor)

    elif algorithm == "A*":
        parent, search_order = astar(doors, start, finish)  # Запускаем новый поиск.

    else:
        raise ValueError('Выбери алгоритм "BFS" или "A*"')  # Подсказка на случай опечатки.

    search_ms = (perf_counter() - search_started) * 1000  # Время выбранного поиска в мс.
    # Если алгоритм не смог добраться до финиша.
    if finish not in parent:
        return [], search_order, search_ms

    # 3. Собираем найденную дорожку по записям «откуда пришли».
    path = []  # Сюда запишем клетки маршрута.
    current = finish  # Начинаем восстанавливать путь с финиша.

    while current is not None:  # Продолжаем, пока есть клетка для записи.
        path.append(current)  # Добавляем её в маршрут.
        current = parent[current]  # Возвращаемся на одну клетку по записи.

    path.reverse()  # Разворачиваем маршрут: теперь он идёт от старта к финишу.
    return path, search_order, search_ms



cell_size = min(40, 600 // size)   # Размер одной клетки.
padding = min(3, cell_size // 4)  # Отступ голубого квадрата от стен.
# Толщина зелёной линии маршрута.
line_width = max(1, min(4, cell_size // 5))

# Радиус синей и красной точек.
radius = max(1, min(6, cell_size // 3))
door_margin = min(2, cell_size // 4)  # Отступ от края стены.
# Количество элементов, которые показываем за один кадр.
batch_size = max(1, size * size // 100)

# Задержка между кадрами в миллисекундах.
animation_delay = 20
margin = 10  # Оставляем по краям картинки немного свободного места.
edge = margin + size * cell_size  # Здесь закончится сетка справа и снизу.

window = tk.Tk()  # Создаём окно программы.
window.title("Лабиринт — открываем проходы")  # Подпись вверху окна.

canvas = tk.Canvas(window, width=edge + margin, height=edge + margin, bg="white")
canvas.pack()  # Помещаем белый холст в окно.

stats_label = tk.Label(window, text="", justify="left")
stats_label.pack(pady=6)

# Рисуем сетку. Для 10 клеток нужны 11 граничных линий.
for i in range(size + 1):
    pos = margin + i * cell_size  # Положение очередной линии.
    canvas.create_line(pos, margin, pos, edge)  # Вертикальная линия.
    canvas.create_line(margin, pos, edge, pos)  # Горизонтальная линия.

def draw_path():

    points = []  # Список координат зелёной линии.

    # Собираем координаты всех клеток маршрута.
    for row, col in path:

        x = margin + col * cell_size + cell_size // 2
        y = margin + row * cell_size + cell_size // 2

        points.extend([x, y])  # Добавляем координаты точки.

    # Рисуем линию после завершения цикла.
    if len(points) >= 4:
        canvas.create_line(
            points,
            fill="green",
            width=line_width,
            tags="search"
        )

    # Рисуем стартовую и конечную точки.
    for cell, color in [(start, "blue"), (finish, "red")]:

        row, col = cell

        x = margin + col * cell_size + cell_size // 2
        y = margin + row * cell_size + cell_size // 2

        canvas.create_oval(
            x - radius, y - radius,
            x + radius, y + radius,
            fill=color,
            outline=color,
            tags="search"
        )
                           
            

def show_search(index):

    # Все исследованные клетки показаны.
    if index >= len(search_order):

        # Рисуем маршрут и точки старта и финиша.
        draw_path()

        # Если удалось найти путь.
        if path:

            results[algorithm] = (
                f"{algorithm}: {len(path) - 1} шагов, "
                f"{len(search_order)} клеток, "
                f"{search_ms:.3f} мс"
            )

        else:

            # Если обхода не существует.
            results[algorithm] = (
                f"{algorithm}: путь не найден! "
                f"{len(search_order)} клеток, "
                f"{search_ms:.3f} мс"
            )

        # Показываем статистику.
        stats_label.config(text="\n".join(results.values()))

        # Включаем кнопки поиска.
        bfs_button.config(state="normal")
        astar_button.config(state="normal")

        # Разрешаем разрушение, если есть промежуточные клетки.
        if len(path) > 2:
            destroy_button.config(state="normal")

        return
    # Определяем границу текущей группы клеток.
    end = min(index + batch_size, len(search_order))

    # Перебираем все клетки текущей группы.
    for i in range(index, end):

        row, col = search_order[i]  # Получаем адрес клетки.

        x = margin + col * cell_size  # Координата по горизонтали.
        y = margin + row * cell_size  # Координата по вертикали.

        # Закрашиваем клетку голубым цветом.
        canvas.create_rectangle(
            x + padding, y + padding,
            x + cell_size - padding,
            y + cell_size - padding,
            fill="lightblue",
            outline="",
            tags="search"
        )

    # Через заданную паузу показываем следующую группу.
    window.after(animation_delay, show_search, end)

results = {}  # Здесь храним отдельную строку результата для каждого алгоритма.


def start_search(name):
    # Эти переменные читают уже написанные функции draw_path и show_search.
    global algorithm, path, search_order, search_ms

    algorithm = name  # Сохраняем название нажатой кнопки.
    path, search_order, search_ms = solve(name)  # Запускаем поиск на готовом поле.

    canvas.delete("search")  # Убираем квадраты, линию и точки прошлого запуска.
    bfs_button.config(state="disabled")  # На время анимации отключаем обе кнопки.
    astar_button.config(state="disabled")
    destroy_button.config(state="disabled")
    show_search(0)  # Начинаем показывать результат с первой проверенной клетки.


# Обработка нажатия кнопки разрушения пути.
def break_path():

    # Получаем адрес заблокированной клетки.
    blocked = destroy_path(doors, path)

    # Если блокировать нечего, завершаем функцию.
    if blocked is None:
        return

    # Получаем строку и столбец клетки.
    row, col = blocked

    # Вычисляем координаты на холсте.
    x = margin + col * cell_size
    y = margin + row * cell_size

    # Рисуем чёрную заблокированную клетку.
    canvas.create_rectangle(
        x + 1,
        y + 1,
        x + cell_size - 1,
        y + cell_size - 1,
        fill="black",
        outline="",
        tags="blocked"
    )

    # Выводим адрес разрушенной клетки.
    print("Заблокирована клетка:", blocked)

    # Очищаем результаты предыдущего лабиринта.
    results.clear()
    stats_label.config(text="")

    # Повторяем поиск последним выбранным алгоритмом.
    start_search(algorithm)

buttons = tk.Frame(window)  # Создаём место для двух кнопок.
buttons.pack(pady=4)  # Размещаем его в окне с небольшим отступом.

bfs_button = tk.Button(
    buttons, text="Запустить BFS",
    command=lambda: start_search("BFS"), state="disabled"
)
bfs_button.pack(side="left", padx=4)  # Ставим первую кнопку слева.

astar_button = tk.Button(
    buttons, text="Запустить A*",
    command=lambda: start_search("A*"), state="disabled"
)

# Кнопка разрушения пути.
destroy_button = tk.Button(
    buttons,
    text="Разрушить путь",
    command=break_path,
    state="disabled"
)

destroy_button.pack(side="left", padx=4)

astar_button.pack(side="left", padx=4)  # Ставим вторую рядом с первой.

# Эта функция показывает  дверь из списка passages.
def show_passage(index):

    # Проверяем, все ли двери открыты.
    if index >= len(passages):

        start_search("BFS")  # Автоматически запускаем BFS.

        return  # Завершаем построение лабиринта.

    # Определяем границу текущей группы дверей.
    end = min(index + batch_size, len(passages))

    # Открываем несколько дверей за один кадр.
    for i in range(index, end):

        first, second = passages[i]  # Получаем одну дверь.

        r1, c1 = first  # Координаты первой клетки.
        r2, c2 = second  # Координаты второй клетки.

        # Клетки расположены друг под другом.
        if r1 != r2:

            y = margin + max(r1, r2) * cell_size
            x = margin + c1 * cell_size

            # Стираем горизонтальную стену.
            canvas.create_line(
                x + door_margin, y,
                x + cell_size - door_margin, y,
                fill="white", width=3
            )

        # Клетки расположены рядом по горизонтали.
        else:

            x = margin + max(c1, c2) * cell_size
            y = margin + r1 * cell_size

            # Стираем вертикальную стену.
            canvas.create_line(
                x, y + door_margin,
                x, y + cell_size - door_margin,
                fill="white", width=3
            )

    # Переходим к следующей группе дверей.
    window.after(animation_delay, show_passage, end)

window.after(500, show_passage, 0)  # Даём увидеть сетку, затем показываем дверь № 0.
window.mainloop()  # Окно остаётся открытым и выполняет запланированное рисование.