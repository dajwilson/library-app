from extensions import db
from datetime import datetime

class Member(db.Model):
    __tablename__ = "members"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100),nullable=False)
    last_name = db.Column(db.String(100),nullable=False)
    email = db.Column(db.String(255),unique=True,nullable=False)
    join_date = db.Column(db.DateTime,default=datetime.utcnow,nullable=False)

    loans = db.relationship(
        "Loan",
        back_populates="member",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Member {self.first_name} {self.last_name}>"