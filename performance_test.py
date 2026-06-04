import time
import random
from data_manager import DataManager
from product import Product

def generate_test_data(count):
    movies = []
    categories = ["Драма", "Комедия", "Боевик", "Криминал", "Фэнтези", "Ужасы", "Триллер"]
    names = [
        "Побег из Шоушенка", "Крёстный отец", "Тёмный рыцарь", "Криминальное чтиво",
        "Властелин колец", "Форрест Гамп", "Начало", "Матрица", "Бойцовский клуб",
        "Криминальное чтиво", "Гладиатор", "Хороший плохой злой", "Один дома",
        "Титаник", "Аватар", "Джокер", "Оппенгеймер", "Дюна", "Интерстеллар"
    ]
    
    for i in range(count):
        article = f"{i+1:04d}"
        name = random.choice(names) + f" {i+1}"
        year = random.randint(1960, 2025)
        budget = random.randint(1000000, 300000000)
        category = random.choice(categories)
        movies.append(Product(article, name, year, budget, category))
    
    return movies

def test_performance():
    sizes = [100, 500, 1000, 3000]
    results = []

    print("ТЕСТ ПРОИЗВОДИТЕЛЬНОСТИ СТРУКТУР ДАННЫХ")
    
    for size in sizes:
        print(f"\n Размер данных: {size} записей")
        
        # Создаём тестовые данные
        movies = generate_test_data(size)

        dm = DataManager()
        start = time.perf_counter()
        for movie in movies:
            dm.add_product(movie)
        insert_time = (time.perf_counter() - start) * 1000 / size

        random_articles = [random.choice(movies).article for _ in range(1000)]
        start = time.perf_counter()
        for article in random_articles:
            dm.get_product(article)
        search_time = (time.perf_counter() - start) * 1000 / 1000

        start = time.perf_counter()
        sorted_by_year = dm.get_sorted_by_year()
        sort_time = (time.perf_counter() - start) * 1000  # мс

        for _ in range(size // 2):
            art1 = random.choice(movies).article
            art2 = random.choice(movies).article
            if art1 != art2:
                try:
                    dm.add_relation(art1, art2)
                except:
                    pass
        
        start = time.perf_counter()

        test_article = movies[0].article
        try:
            recommendations = dm.recommend(test_article, max_depth=2)
        except:
            recommendations = []
        rec_time = (time.perf_counter() - start) * 1000  # мс
        
        results.append({
            'size': size,
            'insert': insert_time,
            'search': search_time,
            'sort': sort_time,
            'recommend': rec_time
        })
        
        print(f"  Вставка: {insert_time:.3f} мс/книгу")
        print(f"  Поиск (HT): {search_time:.3f} мс")
        print(f"  Сортировка: {sort_time:.3f} мс")
        print(f"  Рекомендации (BFS): {rec_time:3f} мс")