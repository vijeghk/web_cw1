# app/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, ValidationError
from app.models import Income, Expenditure, Goal
from app import db

class IncomeForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=1, max=100)])
    amount = FloatField('Amount', validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField('Add Income')

    def validate_name(self, name):
        income = Income.query.filter_by(name=name.data).first()
        if income:
            raise ValidationError('Income name must be unique.')

class ExpenditureForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=1, max=100)])
    amount = FloatField('Amount', validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField('Add Expenditure')

    def validate_name(self, name):
        expenditure = Expenditure.query.filter_by(name=name.data).first()
        if expenditure:
            raise ValidationError('Expenditure name must be unique.')

class EditItemForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=1, max=100)])
    amount = FloatField('Amount', validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField('Update')

class GoalForm(FlaskForm):
    target = FloatField('Savings Goal', validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField('Set Goal')

class EditGoalForm(FlaskForm):
    target = FloatField('Savings Goal', validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField('Update Goal')

    def validate_target(self, target):
        if target.data <= 0:
            raise ValidationError('Goal must be greater than zero.')