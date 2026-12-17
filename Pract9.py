import os

FILENAME = "books.txt"

# Глобальный список для хранения книг (без ООП)
books = []


def load_books():
    """Чтение каталога из файла при запуске"""
    global books
    books = []
    if not os.path.exists(FILENAME):
        return
    with open(FILENAME, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # Формат: id;название;автор;год;всего;выдано
            parts = line.split(";")
            if len(parts) == 6:
                books.append({
                    "id": int(parts[0]),
                    "title": parts[1],
                    "author": parts[2],
                    "year": int(parts[3]),
                    "total": int(parts[4]),
                    "issued": int(parts[5])
                })


def save_books():
    """Перезапись файла после изменений"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        for b in books:
            f.write(f"{b['id']};{b['title']};{b['author']};{b['year']};{b['total']};{b['issued']}\n")


def get_free(b):
    """Свободные экземпляры = всего - выдано"""
    return b["total"] - b["issued"]


def show_all():
    if not books:
        print("Каталог пуст.")
        return
    print(f"{'ID':<4} {'Название':<30} {'Автор':<20} {'Год':<6} {'Всего':<6} {'Выдано':<7} {'Свободно':<8}")
    print("-" * 85)
    for b in books:
        print(
            f"{b['id']:<4} {b['title']:<30} {b['author']:<20} {b['year']:<6} {b['total']:<6} {b['issued']:<7} {get_free(b):<8}")


def add_book():
    try:
        new_id = max([b["id"] for b in books], default=0) + 1
        title = input("Название: ").strip()
        author = input("Автор: ").strip()
        year = int(input("Год издания: "))
        total = int(input("Всего экземпляров: "))
        if total < 0: raise ValueError
        books.append({
            "id": new_id, "title": title, "author": author,
            "year": year, "total": total, "issued": 0
        })
        save_books()
        print("Книга добавлена.")
    except ValueError:
        print("Ошибка ввода чисел. Книга не добавлена.")


def find_book():
    query = input("Введите фрагмент названия или автора: ").strip().lower()
    found = [b for b in books if query in b["title"].lower() or query in b["author"].lower()]
    if not found:
        print("Ничего не найдено.")
    else:
        for b in found:
            print(f"ID: {b['id']} | {b['title']} | {b['author']} | {b['year']} | Свободно: {get_free(b)}")


def edit_book():
    try:
        book_id = int(input("Введите ID книги для изменения: "))
        book = next((b for b in books if b["id"] == book_id), None)
        if not book:
            print("Книга не найдена.")
            return
        book["title"] = input(f"Название ({book['title']}): ").strip() or book["title"]
        book["author"] = input(f"Автор ({book['author']}): ").strip() or book["author"]
        year = input(f"Год ({book['year']}): ").strip()
        if year: book["year"] = int(year)
        total = input(f"Всего экземпляров ({book['total']}): ").strip()
        if total:
            new_total = int(total)
            if new_total >= book["issued"]:
                book["total"] = new_total
            else:
                print("Нельзя установить всего меньше, чем уже выдано!")
        save_books()
        print("Данные обновлены.")
    except ValueError:
        print("Ошибка ввода.")


def delete_book():
    try:
        book_id = int(input("Введите ID книги для удаления: "))
        global books
        for i, b in enumerate(books):
            if b["id"] == book_id:
                del books[i]
                save_books()
                print("Книга удалена.")
                return
        print("Книга не найдена.")
    except ValueError:
        print("Ошибка ввода ID.")


def issue_book():
    try:
        book_id = int(input("Введите ID книги для выдачи: "))
        book = next((b for b in books if b["id"] == book_id), None)
        if not book:
            print("Книга не найдена.")
            return
        count = int(input("Сколько экземпляров выдать? "))
        if count <= 0:
            print("Число должно быть положительным.")
            return
        if get_free(book) >= count:
            book["issued"] += count
            save_books()
            print("Выдано успешно.")
        else:
            print(f"Недостаточно свободных экземпляров. Свободно: {get_free(book)}")
    except ValueError:
        print("Ошибка ввода.")


def return_book():
    try:
        book_id = int(input("Введите ID книги для возврата: "))
        book = next((b for b in books if b["id"] == book_id), None)
        if not book:
            print("Книга не найдена.")
            return
        count = int(input("Сколько экземпляров возвращено? "))
        if count <= 0:
            print("Число должно быть положительным.")
            return
        if book["issued"] >= count:
            book["issued"] -= count
            save_books()
            print("Возврат принят.")
        else:
            print(f"Нельзя вернуть больше, чем выдано. Выдано: {book['issued']}")
    except ValueError:
        print("Ошибка ввода.")


def stats():
    if not books:
        print("Нет данных для статистики.")
        return
    print(f"{'Наименование':<30} {'Всего':<6} {'Выдано':<7} {'Свободно':<8}")
    print("-" * 55)
    for b in books:
        print(f"{b['title']:<30} {b['total']:<6} {b['issued']:<7} {get_free(b):<8}")


def main():
    load_books()
    while True:
        print("\n--- МЕНЮ БИБЛИОТЕКИ ---")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Найти по фрагменту названия или автора")
        print("4. Изменить книгу")
        print("5. Удалить книгу")
        print("6. Выдать экземпляры")
        print("7. Принять возврат")
        print("8. Статистика")
        print("9. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_all()
        elif choice == "2":
            add_book()
        elif choice == "3":
            find_book()
        elif choice == "4":
            edit_book()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            issue_book()
        elif choice == "7":
            return_book()
        elif choice == "8":
            stats()
        elif choice == "9":
            save_books()  # По условию перед выходом записываем еще раз
            print("Сохранение и выход...")
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()