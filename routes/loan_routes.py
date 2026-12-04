from flask import Blueprint, jsonify, request
from models.book import Book
from models.loan import Loan
from models.member import Member
from extensions import db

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
                "due_date": loan.due_date
            }
        }
    ), 200