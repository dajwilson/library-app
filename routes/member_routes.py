from flask import Blueprint, jsonify, request
from models.member import Member
from extensions import db

member_bp = Blueprint(
    "member_bp",
    __name__
)

@member_bp.route("/members", methods=['GET'])
def get_members():

    members = Member.query.all()

    result = []

    for member in members:
        result.append(
            {
                "id": member.id,
                "first_name": member.first_name,
                "last_name": member.last_name,
                "email": member.email
            }
        )

    return jsonify(result)

@member_bp.route('/members', methods=['POST'])
def add_member():
    data = request.get_json()
    
    new_member = Member(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email']
    )
    db.session.add(new_member)
    db.session.commit()
    
    return jsonify(
        {
            "message": "User created", 
            "user": {
                "id": new_member.id, 
                "first_name": new_member.first_name,
                "last_name": new_member.last_name
            }
        }
        ), 201

@member_bp.route('/members/<int:id>', methods=['PUT'])
def update_member(id):
    member = Member.query.get_or_404(id)
    
    data = request.get_json()
    
    member.first_name = data.get('first_name', member.first_name)
    member.last_name = data.get('last_name', member.last_name)
    member.email = data.get('email', member.email)
    member.join_date = data.get('join_date', member.join_date)
    
    db.session.commit()
    
    return jsonify(
        {
            "message": "User updated", 
            "user": {
                "id": member.id, 
                "first_name": member.first_name, 
                "last_name": member.last_name
            }
        }
    ), 200

@member_bp.route('/members/<int:id>', methods=['DELETE'])
def delete_member(id):
    member = Member.query.get_or_404(id)
    
    data = request.get_json()
    
    db.session.delete(member)
    
    db.session.commit()
    
    return jsonify(
        {
            "message": "User deleted"
        }
    ), 200

@member_bp.route('/members/<int:id>', methods=['GET'])
def get_user_by_id(id):
    member = Member.query.get_or_404(id)

    return jsonify(
        {
            "message": "User found",
            "user": {
                "id": member.id,
                "first_name": member.first_name,
                "last_name": member.last_name
            }
        }
    )