# manage_db.py
from app import app  # ดึง app มาเพื่อให้รู้ Config ของ SQLite
from models import db, Category, Product, RepairPortfolio # ดึง Models มาสร้าง Table

def init_database():
    with app.app_context():
        # 1. สร้าง Table ทั้งหมดตามที่เขียนไว้ใน models.py
        db.create_all()
        print("✅ สร้าง Table ใน office_shop.db เรียบร้อย!")

        # 2. เพิ่มข้อมูลตัวอย่าง (ถ้ายังไม่มี)
        if not Category.query.first():
            cat1 = Category(name="อุปกรณ์คอมพิวเตอร์")
            cat2 = Category(name="เครื่องพิมพ์และหมึก")
            db.session.add_all([cat1, cat2])
            db.session.commit()
            print("✅ เพิ่มหมวดหมู่ตัวอย่างเรียบร้อย!")

        # 3. เพิ่มผลงานซ่อมตัวอย่าง (Portfolio)
        if not RepairPortfolio.query.first():
            repair1 = RepairPortfolio(
                title="ซ่อมบอร์ด MacBook Air M1",
                device_type="Notebook",
                details="อาการเปิดไม่ติด ตรวจพบลายวงจรขาด ทำการต่อลายและเปลี่ยน IC ใหม่",
                before_img="mac_before.jpg",
                after_img="mac_after.jpg"
            )
            db.session.add(repair1)
            db.session.commit()
            print("✅ เพิ่มผลงานซ่อมตัวอย่างเรียบร้อย!")

if __name__ == '__main__':
    init_database()