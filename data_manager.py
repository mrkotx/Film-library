from hash_table import HashTable
from sorting import quick_sort
from avl_tree import AVLTree
from graph import Graph

from collections import deque

class DataManager:
    def __init__(self):
        self.hash_table = HashTable(size=1000)
        self.tree_by_year = AVLTree()
        self.tree_by_name = AVLTree()
        self.graph = Graph(directed=False)

    def add_product(self, product):
        if self.hash_table.find(product.article) is not None:
            raise ValueError(f"Фильм с артикулом {product.article} уже существует.")
        self.hash_table.insert(product.article, product)
        self.tree_by_year.insert((product.year, product.article))
        self.tree_by_name.insert((product.name, product.article))
        self.graph.add_node(product.article)

    def get_product(self, article):
        return self.hash_table.find(article)

    def update_product(self, article, **kwargs):
        product = self.get_product(article)
        if not product:
            raise KeyError("Фильм не найден")
        if 'year' in kwargs and kwargs['year'] != product.year:
            self.tree_by_year.delete((product.year, article))
            self.tree_by_year.insert((kwargs['year'], article))
        if 'name' in kwargs and kwargs['name'] != product.name:
            self.tree_by_name.delete((product.name, article))
            self.tree_by_name.insert((kwargs['name'], article))
        # Обновляем поля
        for key, val in kwargs.items():
            setattr(product, key, val)

    def delete_product(self, article):
        product = self.get_product(article)
        if not product:
            raise KeyError("Фильм не найден")
        self.hash_table.delete(article)
        self.tree_by_year.delete((product.price, article))
        self.tree_by_name.delete((product.name, article))
        self.graph.remove_node(article)

    def get_sorted_by_year(self, reverse=False):
        pairs = self.tree_by_year._in_order()
        products = [self.get_product(art) for (_, art) in pairs]
        if reverse:
            products.reverse()
        return products

    def get_sorted_by_name(self, reverse=False):
        pairs = self.tree_by_name._in_order()
        products = [self.get_product(art) for (_, art) in pairs]
        if reverse:
            products.reverse()
        return products

    def add_relation(self, art1, art2, weight=1.0):
        self.graph.add_edge(art1, art2, weight)

    def recommend(self, article, max_depth=2):
        if not self.graph.has_node(article):
            raise KeyError("Фильм не найден")
        visited = set()
        queue = deque()
        queue.append((article, 0))
        visited.add(article)
        result = []
        while queue:
            node, depth = queue.popleft()
            if 0 < depth <= max_depth:
                result.append(node)
            if depth >= max_depth:
                continue
            for neighbor in self.graph.get_neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, depth + 1))
        return [self.get_product(art) for art in result]

    def generate_report(self, sort_by='year'):
        all_products = list(self.hash_table.values())
        if not all_products:
            print("Список пустой")
            return []
        if sort_by == 'year':
            key_func = lambda p: p.year
        elif sort_by == 'name':
            key_func = lambda p: p.name
        else:
            raise ValueError("Неизвестное поле для сортировки")
        sorted_products = quick_sort(all_products, key=key_func)
        return sorted_products
