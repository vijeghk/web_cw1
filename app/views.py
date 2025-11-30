# app/views.py
from flask import render_template, flash, redirect, url_for, request
from app import app, db
from app.forms import IncomeForm, ExpenditureForm, EditItemForm, GoalForm, EditGoalForm
from app.models import Income, Expenditure, Goal

@app.route('/')
@app.route('/index')
def index():
    total_income = db.session.query(db.func.sum(Income.amount)).scalar() or 0.0
    total_expenditure = db.session.query(db.func.sum(Expenditure.amount)).scalar() or 0.0
    net = total_income - total_expenditure
    goal = Goal.query.first()
    progress = goal.progress if goal else 0

    if total_income == 0 and total_expenditure == 0:
        message = "No incomes or expenditures yet. Add some to get started!"
    else:
        message = None

    return render_template('index.html',
                           total_income=total_income,
                           total_expenditure=total_expenditure,
                           net=net,
                           goal=goal,
                           progress=progress,
                           message=message)

@app.route('/add_income', methods=['GET', 'POST'])
def add_income():
    form = IncomeForm()
    if form.validate_on_submit():
        income = Income(name=form.name.data, amount=form.amount.data)
        db.session.add(income)
        db.session.commit()
        flash('Income added successfully!')
        return redirect(url_for('index'))
    return render_template('add_income.html', form=form, title='Add Income')

@app.route('/add_expenditure', methods=['GET', 'POST'])
def add_expenditure():
    form = ExpenditureForm()
    if form.validate_on_submit():
        expenditure = Expenditure(name=form.name.data, amount=form.amount.data)
        db.session.add(expenditure)
        db.session.commit()
        flash('Expenditure added successfully!')
        return redirect(url_for('index'))
    return render_template('add_expenditure.html', form=form, title='Add Expenditure')

@app.route('/incomes')
def incomes():
    incomes = Income.query.all()
    return render_template('list_incomes.html', items=incomes, type='Income')

@app.route('/expenditures')
def expenditures():
    expenditures = Expenditure.query.all()
    return render_template('list_expenditures.html', items=expenditures, type='Expenditure')

@app.route('/edit_income/<int:id>', methods=['GET', 'POST'])
def edit_income(id):
    income = Income.query.get_or_404(id)
    form = EditItemForm(obj=income)
    if form.validate_on_submit():
        # Check uniqueness excluding current
        existing = Income.query.filter(Income.name == form.name.data, Income.id != id).first()
        if existing:
            flash('Name must be unique.')
            return render_template('edit_item.html', form=form, item=income, type='Income')
        income.name = form.name.data
        income.amount = form.amount.data
        db.session.commit()
        flash('Income updated successfully!')
        return redirect(url_for('incomes'))
    return render_template('edit_item.html', form=form, item=income, type='Income')

@app.route('/edit_expenditure/<int:id>', methods=['GET', 'POST'])
def edit_expenditure(id):
    expenditure = Expenditure.query.get_or_404(id)
    form = EditItemForm(obj=expenditure)
    if form.validate_on_submit():
        existing = Expenditure.query.filter(Expenditure.name == form.name.data, Expenditure.id != id).first()
        if existing:
            flash('Name must be unique.')
            return render_template('edit_item.html', form=form, item=expenditure, type='Expenditure')
        expenditure.name = form.name.data
        expenditure.amount = form.amount.data
        db.session.commit()
        flash('Expenditure updated successfully!')
        return redirect(url_for('expenditures'))
    return render_template('edit_item.html', form=form, item=expenditure, type='Expenditure')

@app.route('/delete_income/<int:id>')
def delete_income(id):
    income = Income.query.get_or_404(id)
    db.session.delete(income)
    db.session.commit()
    flash('Income deleted successfully!')
    return redirect(url_for('incomes'))

@app.route('/delete_expenditure/<int:id>')
def delete_expenditure(id):
    expenditure = Expenditure.query.get_or_404(id)
    db.session.delete(expenditure)
    db.session.commit()
    flash('Expenditure deleted successfully!')
    return redirect(url_for('expenditures'))

@app.route('/add_goal', methods=['GET', 'POST'])
def add_goal():
    existing_goal = Goal.query.first()
    if existing_goal:
        flash('You already have a goal. Edit it instead.')
        return redirect(url_for('edit_goal'))
    form = GoalForm()
    if form.validate_on_submit():
        goal = Goal(target=form.target.data)
        db.session.add(goal)
        db.session.commit()
        flash('Goal added successfully!')
        return redirect(url_for('index'))
    return render_template('goal.html', form=form, title='Add Savings Goal', action='add')

@app.route('/edit_goal', methods=['GET', 'POST'])
def edit_goal():
    goal = Goal.query.first()
    if not goal:
        flash('No goal exists. Add one first.')
        return redirect(url_for('add_goal'))
    form = EditGoalForm(obj=goal)
    if form.validate_on_submit():
        goal.target = form.target.data
        db.session.commit()
        flash('Goal updated successfully!')
        return redirect(url_for('index'))
    return render_template('goal.html', form=form, title='Edit Savings Goal', action='edit')

@app.route('/delete_goal')
def delete_goal():
    goal = Goal.query.first()
    if goal:
        db.session.delete(goal)
        db.session.commit()
        flash('Goal deleted successfully!')
    else:
        flash('No goal to delete.')
    return redirect(url_for('index'))