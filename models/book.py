from extensions import db

class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(
        db.Integer, 
        primary_key=True
    )
    
    title = db.Column(
        db.String(200),
        nullable=False
    )
    
    author = db.Column(
        db.String(200),
        nullable=False
    )
    
    genre = db.Column(
        db.String(100)
    )
    
    publication_year = db.Column(
        db.Integer
    )

    loans = db.relationship(
        "Loan", back_populates="book"
    )