from flask import Flask, render_template, request, jsonify
from data_manager import DataManager
from product import Product
from performance_test import test_performance

test_performance()
app = Flask(__name__)
dm = DataManager()

# Тестовые данные
def init_test_data():
    test_movies = [
        Product("001", "Побег из Шоушенка", 1994, 25000000, "Драма"),
        Product("002", "Крёстный отец", 1972, 6000000, "Криминал"),
        Product("003", "Тёмный рыцарь", 2008, 185000000, "Боевик"),
        Product("004", "Криминальное чтиво", 1994, 8500000, "Криминал"),
    ]
    for movie in test_movies:
        try:
            dm.add_product(movie)
        except ValueError:
            pass
    try:
        dm.add_relation("001", "002")
        dm.add_relation("001", "004")
        dm.add_relation("002", "003")
    except:
        pass

init_test_data()

@app.route('/')
def index():
    return render_template('index.html')

# API endpoints
@app.route('/api/movies')
def get_movies():
    return jsonify([m.__dict__ for m in dm.hash_table.values()])

@app.route('/api/movie', methods=['POST'])
def add_movie():
    data = request.json
    try:
        movie = Product(data['article'], data['name'], int(data['year']), int(data['budget']), data['category'])
        dm.add_product(movie)
        return jsonify({'success': True, 'message': 'Фильм добавлен'})
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/movie/<article>', methods=['DELETE'])
def delete_movie(article):
    try:
        dm.delete_product(article)
        return jsonify({'success': True, 'message': 'Фильм удалён'})
    except KeyError as e:
        return jsonify({'success': False, 'message': str(e)}), 404

@app.route('/api/movie/<article>', methods=['PUT'])
def update_movie(article):
    data = request.json
    try:
        updates = {}
        if 'name' in data:
            updates['name'] = data['name']
        if 'year' in data:
            updates['year'] = int(data['year'])
        if 'budget' in data:
            updates['budget'] = int(data['budget'])
        if 'category' in data:
            updates['category'] = data['category']
        if updates:
            dm.update_product(article, **updates)
        return jsonify({'success': True, 'message': 'Фильм обновлён'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/sort/<by>')
def get_sorted(by):
    reverse = request.args.get('reverse', 'false').lower() == 'true'
    if by == 'year':
        movies = dm.get_sorted_by_year(reverse=reverse)
    elif by == 'name':
        movies = dm.get_sorted_by_name(reverse=reverse)
    else:
        movies = list(dm.hash_table.values())
    return jsonify([m.__dict__ for m in movies])

@app.route('/api/recommend/<article>')
def get_recommendations(article):
    try:
        recs = dm.recommend(article, max_depth=2)
        return jsonify([m.__dict__ for m in recs])
    except KeyError as e:
        return jsonify({'error': str(e)}), 404

@app.route('/api/relation', methods=['POST'])
def add_relation():
    data = request.json
    try:
        dm.add_relation(data['article1'], data['article2'], data.get('weight', 1.0))
        return jsonify({'success': True, 'message': 'Связь добавлена'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/report/<sort_by>')
def get_report(sort_by):
    try:
        report = dm.generate_report(sort_by=sort_by)
        return jsonify([m.__dict__ for m in report])
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)