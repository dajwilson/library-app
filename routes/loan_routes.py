from flask import Blueprint, jsonify, request
from models.book import Book
from models.loan import Loan
from models.member import Member
from extensions import db
from helpers.loan_helper import create_due_date

loan_bp = Blueprint(
    "loan_bp",
    __name__
)

@loan_bp.route("/loans", methods=['GET'])
def get_loans():

    loans = Loan.query.all()

    result = []

    for loan in loans:
        result.append(
            {
                "id": loan.id,
                "book_id": loan.book_id,
                "member_id": loan.member_id,
                "borrow_date": loan.borrow_date,
                "due_date": loan.due_date,
                "returned_date": loan.returned_date,
            }
        ), 200

    return jsonify(result)

@loan_bp.route("/loans/<int:id>", methods=['GET'])
def get_loan_by_id(id):
    loan = Loan.query.get_or_404(id)

    return jsonify(
        {
            "message": "Loan found",
            "loan" : {
                "id": loan.id,
                "book_id": loan.book_id,
                "member_id": loan.member_id,
                "borrow_date": loan.borrow_date,
                "due_date": loan.due_date,
                "returned_date": loan.returned_date,
            }
        }
    ), 200

@loan_bp.route("/loans", methods=['POST'])
def create_loan():
    data = request.get_json()

    new_loan = Loan(
        book_id=data['book_id'],
        member_id=data['member_id'],
        due_date=create_due_date()
    )

    db.session.add(new_loan)
    db.session.commit()

    return jsonify(
        {
            "message": "Loan created",
            "loan": {
                "id": new_loan.id,
                "member_id": new_loan.member_id,
                "book_id": new_loan.book_id,
                "borrow_date": new_loan.borrow_date,
                "due_date": new_loan.due_date

            }
        }
    ), 201

@loan_bp.route("/loans/<int:id>", methods=['PUT'])
def update_loan(id):
    loan = Loan.query.get_or_404(id)
    data = request.get_json()

    loan.due_date = data.get('due_date', loan.due_date)

    return jsonify(
        {
            "message": "Loan updated",
            "loan": {
                "id": loan.id,
                "member_id": loan.member_id,
                "book_id": loan.book_id,
                "due_date": loan.due_date
            }
        }
    ), 200

@loan_bp.route("/loans/<int:id>", methods=['DELETE'])
def delete_loan(id):
    loan = Loan.query.get_or_404(id)

    db.session.delete(loan)
    db.session.commit()
    
    return jsonify(
        {
            "message": "Loan deleted"
        }
    ), 200

