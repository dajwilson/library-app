from flask import Flask
from extensions import db
import models
from routes.member_routes import member_bp
from routes.book_routes import book_bp
from routes.loan_routes import loan_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    
# Registering routes
app.register_blueprint(member_bp)
app.register_blueprint(book_bp)
app.register_blueprint(loan_bp)

if __name__ == "__main__":
    app.run(debug=True)