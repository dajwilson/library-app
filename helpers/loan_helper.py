from datetime import datetime, timedelta
from models.loan import Loan

def create_due_date():
    return datetime.utcnow() + timedelta(days=30)