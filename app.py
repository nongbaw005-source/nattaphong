import os
from flask import Flask, render_template, session, flash
from models import db, Product, RepairPortfolio # Import model มาใช้
from models import Category, Product
from models import Post
# แก้ไขบรรทัด import เดิม
from datetime import datetime
from flask import Flask, request, redirect, url_for, session

# ... โค้ดส่วนอื่นๆ

app = Flask(__name__)

# --- จุดสำคัญ: ต้องบอกตำแหน่งไฟล์ SQLite ให้ถูกต้อง ---
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'office_shop.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ผูก db เข้ากับ app
db.init_app(app)



@app.route('/')
def index():
    # ใช้ try-except กันเหนียว กรณีฐานข้อมูลยังว่างเปล่า หรือ table ยังไม่ถูกสร้าง
    try:
        # ดึงสินค้าใหม่ล่าสุด 4 ชิ้น
        featured_products = Product.query.limit(4).all()
        # ดึงผลงานซ่อมล่าสุด 3 งาน
        recent_repairs = RepairPortfolio.query.order_by(RepairPortfolio.date_done.desc()).limit(3).all()
    except Exception as e:
        print(f"Error: {e}")
        featured_products = []
        recent_repairs = []
    
    return render_template('index.html', products=featured_products, repairs=recent_repairs)

@app.route('/shop')
def shop():
    category_id = request.args.get('category')
    categories = Category.query.all()
    
    if category_id:
        products = Product.query.filter_by(category_id=category_id).all()
    else:
        products = Product.query.all()
        
    return render_template('shop.html', products=products, categories=categories)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    product_id = request.form.get('product_id')
    quantity = int(request.form.get('quantity', 1))
    
    # ตรวจสอบว่ามีตะกร้าใน session หรือยัง
    if 'cart' not in session:
        session['cart'] = {}
    
    cart = session['cart']
    
    # ถ้าสินค้ามีอยู่ในตะกร้าแล้ว ให้เพิ่มจำนวน
    if product_id in cart:
        cart[product_id] += quantity
    else:
        cart[product_id] = quantity
        
    session['cart'] = cart # อัปเดต session
    flash('เพิ่มสินค้าลงในตะกร้าเรียบร้อยแล้ว!', 'success')
    return redirect(url_for('cart'))

@app.route('/cart')
def cart():
    cart = session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for product_id, quantity in cart.items():
        product = Product.query.get(product_id)
        if product:
            item_total = product.price * quantity
            total_price += item_total
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })
            
    return render_template('cart.html', cart_items=cart_items, total_price=total_price)

@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    product_id_str = str(product_id)
    if 'cart' in session:
        if product_id_str in session['cart']:
            del session['cart'][product_id_str]
            session.modified = True # บอก session ว่ามีการแก้ไข
            flash('ลบสินค้าออกจากตะกร้าแล้ว', 'info')
    return redirect(url_for('cart'))

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/repair-services')
def repair_services():
    return render_template('repair_services.html')

@app.route('/portfolio')
def portfolio():
    all_repairs = RepairPortfolio.query.order_by(RepairPortfolio.date_done.desc()).all()
    return render_template('portfolio.html', repairs=all_repairs)

@app.route('/rental_services')
def rental_services():
    # ดึงสินค้าเช่าจาก DB (ต้องใช้ Product model ที่ตั้งค่า is_rental=True)
    rental_printers = Product.query.filter_by(is_rental=True, category_id=1).all() # สมมติ 1 คือ ปริ้นเตอร์
    rental_computers = Product.query.filter_by(is_rental=True, category_id=2).all() # สมมติ 2 คือ คอมพิวเตอร์
    return render_template('rental_services.html', rental_printers=rental_printers, rental_computers=rental_computers)

@app.route('/search')
def search():
    query = request.args.get('q') # รับค่าคำค้นหาจาก input name="q"
    
    # ค้นหาในสินค้า
    products = Product.query.filter(Product.name.contains(query)).all()
    
    # ค้นหาในงานซ่อม
    repairs = RepairPortfolio.query.filter(RepairPortfolio.title.contains(query)).all()
    
    return render_template('search_results.html', products=products, repairs=repairs, query=query)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

@app.route('/blog')
def blog():
    posts = Post.query.order_by(Post.date_posted.desc()).all() # เรียงตามวันที่ใหม่ล่าสุด
    return render_template('blog.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('post_detail.html', post=post)




if __name__ == '__main__':
    with app.app_context():
        db.create_all() # สร้างตารางอัตโนมัติเมื่อรันโปรแกรม
    app.run(host='0.0.0.0', port=5000, debug=True)
    
    
