"""Flask application for DVD Rental database viewer."""
import os
from flask import Flask, jsonify, render_template_string
from flask_cors import CORS
from models import Film, Actor, Customer, Category, Rental, Store

app = Flask(__name__)
CORS(app)


@app.route('/')
def index():
    """Serve the main HTML page."""
    html_path = os.path.join(os.path.dirname(__file__), 'static', 'index.html')
    with open(html_path, 'r') as f:
        return render_template_string(f.read())


@app.route('/api/films')
def get_films():
    """Get all films."""
    try:
        films = Film.get_all(limit=100)
        return jsonify(films)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/films/<int:film_id>')
def get_film(film_id):
    """Get a specific film."""
    try:
        film = Film.get_by_id(film_id)
        if film:
            return jsonify(film)
        return jsonify({'error': 'Film not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/actors')
def get_actors():
    """Get all actors."""
    try:
        actors = Actor.get_all(limit=100)
        return jsonify(actors)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/actors/<int:actor_id>/films')
def get_actor_films(actor_id):
    """Get films for a specific actor."""
    try:
        films = Actor.get_films(actor_id)
        return jsonify(films)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/customers')
def get_customers():
    """Get all customers."""
    try:
        customers = Customer.get_all(limit=100)
        return jsonify(customers)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/categories')
def get_categories():
    """Get all categories."""
    try:
        categories = Category.get_all()
        return jsonify(categories)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/categories/<int:category_id>/films')
def get_category_films(category_id):
    """Get films in a specific category."""
    try:
        films = Category.get_films(category_id)
        return jsonify(films)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/rentals')
def get_rentals():
    """Get recent rentals."""
    try:
        rentals = Rental.get_recent(limit=100)
        return jsonify(rentals)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/stores')
def get_stores():
    """Get all stores."""
    try:
        stores = Store.get_all()
        return jsonify(stores)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5050)
