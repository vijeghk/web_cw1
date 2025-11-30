# app/models.py (I'll add this as it's needed for db)
from app import db
from datetime import datetime

class Income(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    amount = db.Column(db.Float, nullable=False, default=0.0)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    def __repr__(self):
        return f'<Income {self.name}: {self.amount}>'

class Expenditure(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    amount = db.Column(db.Float, nullable=False, default=0.0)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    def __repr__(self):
        return f'<Expenditure {self.name}: {self.amount}>'

class Goal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    target = db.Column(db.Float, nullable=False, default=0.0)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    def __repr__(self):
        return f'<Goal {self.target}>'

    @property
    def progress(self):
        total_income = db.session.query(db.func.sum(Income.amount)).scalar() or 0
        total_expenditure = db.session.query(db.func.sum(Expenditure.amount)).scalar() or 0
        net_savings = total_income - total_expenditure
        if self.target > 0:
            return min((net_savings / self.target) * 100, 100)
        return 0