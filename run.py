# run.py
from app import app, db

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'Income': Income, 'Expenditure': Expenditure, 'Goal': Goal}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create tables if not exist
    app.run(debug=True)