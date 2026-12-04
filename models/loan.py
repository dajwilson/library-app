from extensions import db
from datetime import datetime

class Loan(db.Model):
    __tablename__ = "loans"

    id = db.Column(
        db.Integer, 
        primary_key=True
    )
    
    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id")
        ,nullable=False
    )
    
    member_id = db.Column(
        db.Integer,
        db.ForeignKey("members.id"),
        nullable=False
    )
    
    borrow_date = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )
    
    due_date = db.Column(
        db.DateTime,
        nullable=False
    )
    
    returned_date = db.Column(
        db.DateTime,
        nullable=True
    )

    member = db.relationship(
        "Member",
        back_populates="loans"
    )
    
    book = db.relationship(
        "Book",
        back_populates="loans"
    )