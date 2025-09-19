from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

# Ensure instance folder exists for SQLite DB
instance_path = os.path.join(os.getcwd(), 'instance')
if not os.path.exists(instance_path):
    os.makedirs(instance_path)

db_path = os.path.join(instance_path, 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'

# Initialize db
db = SQLAlchemy()

# Initialize the database with the app
db.init_app(app)

# Models (same as in app.py)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(50), nullable=False)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    details = db.Column(db.Text, nullable=False)
    order_type = db.Column(db.String(10), nullable=False, default='in')
    date = db.Column(db.DateTime, nullable=False, default=db.func.now())
    product_name = db.Column(db.String(150), nullable=False)
    size = db.Column(db.String(50), nullable=True)
    product_photo = db.Column(db.String(150), nullable=True)
    quantity = db.Column(db.Integer, nullable=False, default=0)
    available_balance = db.Column(db.Integer, nullable=False, default=0)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# In the context, delete the sample order
with app.app_context():
    sample_order = Order.query.filter_by(details='Sample Order Details').first()
    if sample_order:
        db.session.delete(sample_order)
        db.session.commit()
        print("Sample order deleted successfully.")
    else:
        print("Sample order not found.")
