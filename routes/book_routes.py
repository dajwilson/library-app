from flask import Blueprint, jsonify, request
from models.book import Book
from extensions import db

book_bp = Blueprint(
    "book_bp",
    __name__
)

@book_bp.route("/books", methods=['GET'])
def get_books():

    books = Book.query.all()

    result = []

    for book in books:
        result.append(
            {
                "id": book.id,
                "title": book.title,
                "author": book.author,
                "genre": book.genre,
                "publication_year": book.publication_year
            }
        )

    return jsonify(result)

@book_bp.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    
    new_book = Book(
        title=data['title'],
        author=data['author'],
        genre=data['genre'],
        publication_year=data['publication_year']
    )
    db.session.add(new_book)
    db.session.commit()
    
    return jsonify(
        {
            "message": "Book created", 
            "user": {
                "id": new_book.id, 
                "title": new_book.title,
                "author": new_book.author
            }
        }
        ), 201

@book_bp.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = Book.query.get_or_404(id)
    
    data = request.get_json()
    
    book.title = data.get('title', book.title)
    book.author = data.get('author', book.author)
    book.genre = data.get('genre', book.genre)
    book.publication_year = data.get('publication_year', book.publication_year)
    
    db.session.commit()
    
    return jsonify(
        {
            "message": "Book updated", 
            "user": {
                "id": book.id, 
                "title": book.title, 
                "author": book.author
            }
        }
    ), 200

@book_bp.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get_or_404(id)
    
    data = request.get_json()
    
    db.session.delete(book)
    
    db.session.commit()
    
    return jsonify(
        {
            "message": "User deleted"
        }
    ), 200

@book_bp.route('/books/<int:id>', methods=['GET'])
def get_user_by_id(id):
    book = Book.query.get_or_404(id)

    return jsonify(
        {
            "message": "Book found",
            "user": {
                "id": book.id,
                "title": book.title,
                "author": book.author
            }
        }
    )