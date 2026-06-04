from product import Product
from data_manager import DataManager
def main():
    dm = DataManager()
    while True:
        print("\n--- Система управления складом ---")
        print("1. Добавить фильм")
        print("2. Найти фильм по артикулу")
        print("3. Обновить фильм")
        print("4. Удалить фильм")
        print("5. Показать фильмы, отсортированные по году")
        print("6. Показать фильмы, отсортированные по названиям")
        print("7. Добавить связь между фильмами")
        print("8. Получить рекомендации по фильму")
        print("9. Сгенерировать отчёт (быстрая сортировка)")
        print("0. Выход")
        choice = input("Выберите действие: ").strip()

        if choice == '1':
            art = input("Артикул: ")
            name = input("Название: ")
            year = float(input("Год: "))
            budget = int(input("Бюджет: "))
            cat = input("Категория: ")
            try:
                dm.add_product(Product(art, name, year, budget, cat))
                print("Фильм добавлен.")
            except ValueError as e:
                print("Ошибка:", e)

        elif choice == '2':
            art = input("Артикул: ")
            prod = dm.get_product(art)
            if prod:
                print(prod)
            else:
                print("Не найден.")

        elif choice == '3':
            art = input("Артикул фильма для обновления: ")
            prod = dm.get_product(art)
            if not prod:
                print("Не найден.")
                continue
            print("Текущие данные:", prod)
            kwargs = {}
            new_year = input("Год (оставьте пустым, если не менять): ")
            if new_year:
                kwargs['year'] = float(new_year)
            new_budget = input("Бюджет: ")
            if new_budget:
                kwargs['budget'] = int(new_budget)
            if kwargs:
                dm.update_product(art, **kwargs)
                print("Обновлено.")
            else:
                print("Ничего не изменено.")

        elif choice == '5':
            rev = input("Сортировать по возрастанию? (y/n): ").lower() == 'y'
            prods = dm.get_sorted_by_year(reverse=rev)
            for p in prods:
                print(p)
        elif choice == '6':
            rev = input("Сортировать по возрастанию? (y/n): ").lower() == 'y'
            prods = dm.get_sorted_by_name(reverse=rev)
            for p in prods:
                print(p)
        elif choice == '7':
            art1 = input("Артикул первого фильма: ")
            art2 = input("Артикул второго фильма: ")
            dm.add_relation(art1, art2, weight=1.0)
        elif choice == '8':
            art = input("Артикул фильма: ")
            print(dm.recommend(art))
        elif choice == '9':
            print(*dm.generate_report(), sep = '\n')
        elif choice == '0':
            break
main()