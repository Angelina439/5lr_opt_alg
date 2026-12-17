import tkinter as tk
from tkinter import messagebox


def get_settings():

    window = tk.Tk()
    window.title("Настройки лабиринта")
    window.geometry("420x650")
    window.resizable(False, False)

    # Переменные настроек.
    mode = tk.IntVar(value=1)
    size = tk.IntVar(value=10)

    settings = None

    # Выбор режима.
    tk.Label(
        window,
        text="Выберите режим генерации",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Radiobutton(
        window,
        text="Обычный лабиринт",
        variable=mode,
        value=1
    ).pack(anchor="w", padx=40, pady=4)

    tk.Radiobutton(
        window,
        text="Лабиринт с несколькими путями",
        variable=mode,
        value=2
    ).pack(anchor="w", padx=40, pady=4)

    tk.Radiobutton(
        window,
        text="Лабиринт-ловушка",
        variable=mode,
        value=3
    ).pack(anchor="w", padx=40, pady=4)


    # Дополнительное усложнение — оптимизация.
    tk.Radiobutton(
        window,
        text="Оптимизация сложности для A*",
        variable=mode,
        value=4
    ).pack(anchor="w", padx=40, pady=4)

    # Выбор размера.
    tk.Label(
        window,
        text="Размер лабиринта",
        font=("Arial", 15, "bold")
    ).pack(pady=8)

    tk.OptionMenu(
        window, size, 10, 20, 50, 100
    ).pack(pady=4)

    # Ввод зерна генерации.
    tk.Label(
        window,
        text="Зерно генерации (seed)",
        font=("Arial", 15, "bold")
    ).pack(pady=8)

    seed_entry = tk.Entry(window, width=15, justify="center")
    seed_entry.insert(0, "42")
    seed_entry.pack(pady=4)

    # Ввод координат старта.
    tk.Label(
        window,
        text="Старт (строка, столбец)",
        font=("Arial", 15, "bold")
    ).pack(pady=8)

    start_entry = tk.Entry(window, width=15, justify="center")
    start_entry.insert(0, "0, 1")
    start_entry.pack(pady=4)

    # Ввод координат финиша.
    tk.Label(
        window,
        text="Финиш (строка, столбец)",
        font=("Arial", 15, "bold")
    ).pack(pady=8)

    finish_entry = tk.Entry(window, width=15, justify="center")
    finish_entry.pack(pady=4)

    tk.Label(
        window,
        text="Пустой финиш — правый нижний угол",
        fg="gray"
    ).pack()

    # Подтверждение настроек.
    def confirm():

        nonlocal settings

        try:
            seed = int(seed_entry.get())
            n = size.get()  # Выбранный размер поля.

            # Разделяем введённые координаты старта.
            start_row, start_col = start_entry.get().split(",")

            # Преобразуем строки в числа.
            start = (int(start_row), int(start_col))

            # Получаем содержимое поля финиша.
            finish_text = finish_entry.get().strip()

            # Если поле заполнено.
            if finish_text:

                finish_row, finish_col = finish_text.split(",")

                finish = (int(finish_row), int(finish_col))

            else:

                # Автоматически выбираем нижний правый угол.
                finish = (n - 1, n - 1)

        except ValueError:

            messagebox.showerror(
                "Ошибка",
                "Seed должен быть целым числом.\n"
                "Координаты вводи через запятую, например 2, 5."
            )
            return

        # Проверяем границы поля.
        for row, col in [start, finish]:

            if not (0 <= row < n and 0 <= col < n):

                messagebox.showerror(
                    "Ошибка",
                    f"Координаты должны быть от 0 до {n - 1}."
                )
                return

        # Сохраняем пять настроек.
        settings = (mode.get(), n, seed, start, finish)

        window.destroy()

    # Кнопка запуска.
    tk.Button(
        window,
        text="Построить лабиринт",
        command=confirm
    ).pack(pady=15)

    window.mainloop()

    return settings