"""Data models for DVD Rental database."""
from db import execute_query


class Film:
    """Model for Film data."""

    @staticmethod
    def get_all(limit=50):
        """Get all films with a limit."""
        query = """
            SELECT film_id, title, description, release_year,
                   rental_rate, length, rating
            FROM film
            ORDER BY title
            LIMIT %s
        """
        return execute_query(query, (limit,))

    @staticmethod
    def get_by_id(film_id):
        """Get a single film by ID."""
        query = """
            SELECT f.film_id, f.title, f.description, f.release_year,
                   f.rental_rate, f.length, f.rating,
                   l.name as language
            FROM film f
            JOIN language l ON f.language_id = l.language_id
            WHERE f.film_id = %s
        """
        results = execute_query(query, (film_id,))
        return results[0] if results else None


class Actor:
    """Model for Actor data."""

    @staticmethod
    def get_all(limit=50):
        """Get all actors with a limit."""
        query = """
            SELECT actor_id, first_name, last_name
            FROM actor
            ORDER BY last_name, first_name
            LIMIT %s
        """
        return execute_query(query, (limit,))

    @staticmethod
    def get_films(actor_id):
        """Get all films for a specific actor."""
        query = """
            SELECT f.film_id, f.title, f.release_year
            FROM film f
            JOIN film_actor fa ON f.film_id = fa.film_id
            WHERE fa.actor_id = %s
            ORDER BY f.title
        """
        return execute_query(query, (actor_id,))


class Customer:
    """Model for Customer data."""

    @staticmethod
    def get_all(limit=50):
        """Get all customers with a limit."""
        query = """
            SELECT customer_id, first_name, last_name, email,
                   store_id, active
            FROM customer
            ORDER BY last_name, first_name
            LIMIT %s
        """
        return execute_query(query, (limit,))


class Category:
    """Model for Category data."""

    @staticmethod
    def get_all():
        """Get all categories."""
        query = """
            SELECT category_id, name
            FROM category
            ORDER BY name
        """
        return execute_query(query)

    @staticmethod
    def get_films(category_id):
        """Get all films in a specific category."""
        query = """
            SELECT f.film_id, f.title, f.release_year, f.rental_rate
            FROM film f
            JOIN film_category fc ON f.film_id = fc.film_id
            WHERE fc.category_id = %s
            ORDER BY f.title
        """
        return execute_query(query, (category_id,))


class Rental:
    """Model for Rental data."""

    @staticmethod
    def get_recent(limit=50):
        """Get recent rentals."""
        query = """
            SELECT r.rental_id, r.rental_date, r.return_date,
                   c.first_name || ' ' || c.last_name as customer_name,
                   f.title as film_title
            FROM rental r
            JOIN customer c ON r.customer_id = c.customer_id
            JOIN inventory i ON r.inventory_id = i.inventory_id
            JOIN film f ON i.film_id = f.film_id
            ORDER BY r.rental_date DESC
            LIMIT %s
        """
        return execute_query(query, (limit,))


class Store:
    """Model for Store data."""

    @staticmethod
    def get_all():
        """Get all stores."""
        query = """
            SELECT s.store_id,
                   a.address, a.district,
                   c.city,
                   co.country
            FROM store s
            JOIN address a ON s.address_id = a.address_id
            JOIN city c ON a.city_id = c.city_id
            JOIN country co ON c.country_id = co.country_id
        """
        return execute_query(query)
