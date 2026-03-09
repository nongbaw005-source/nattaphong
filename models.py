from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# สร้าง instance ของ db ไว้ที่นี่ (เพื่อให้ไฟล์อื่น import ไปใช้ได้)
db = SQLAlchemy()

# --- 1. หมวดหมู่สินค้า ---
class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    products = db.relationship('Product', backref='category', lazy=True)

# --- 2. สินค้า (สำหรับขาย/เช่า) ---
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    image_file = db.Column(db.String(100), default='default.jpg')
    is_rental = db.Column(db.Boolean, default=False)
    image_file = db.Column(db.String(20), nullable=False, default='default.jpg')
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)

# --- 3. ผลงานการซ่อม (Portfolio) ---
class RepairPortfolio(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    device_type = db.Column(db.String(100))
    details = db.Column(db.Text)
    before_img = db.Column(db.String(100))
    after_img = db.Column(db.String(100))
    date_done = db.Column(db.DateTime, default=datetime.utcnow)


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image_file = db.Column(db.String(20), nullable=True) # ภาพประกอบบทความ
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"Post('{self.title}', '{self.date_posted}')"