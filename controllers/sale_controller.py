from datetime import datetime
from data.db import get_conn
from models.product import Product

class SaleController:
    def get_product(self, code: str) -> Product | None:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT code,name,price,stock FROM products WHERE code=?", (code,))
        row = cur.fetchone()
        conn.close()
        if not row:
            return None
        return Product(code=row[0], name=row[1], price=float(row[2]), stock=int(row[3]))

    def update_stock(self, code: str, qty_delta: int) -> bool:
        """qty_delta negative means subtract from stock."""
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT stock FROM products WHERE code=?", (code,))
        row = cur.fetchone()
        if not row:
            conn.close()
            return False
        stock = int(row[0])
        new_stock = stock + qty_delta
        if new_stock < 0:
            conn.close()
            return False
        cur.execute("UPDATE products SET stock=? WHERE code=?", (new_stock, code))
        conn.commit()
        conn.close()
        return True

    def save_sale(self, cashier_username: str, lines: list[dict], total: float, paid: float, change: float) -> int:
        conn = get_conn()
        cur = conn.cursor()
        dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.execute(
            "INSERT INTO sales(datetime,total,paid,change,cashier_username) VALUES(?,?,?,?,?)",
            (dt, total, paid, change, cashier_username)
        )
        sale_id = cur.lastrowid
        for line in lines:
            cur.execute(
                "INSERT INTO sale_lines(sale_id,product_code,qty,unit_price,line_total) VALUES(?,?,?,?,?)",
                (sale_id, line["code"], line["qty"], line["unit_price"], line["line_total"])
            )
        conn.commit()
        conn.close()
        return int(sale_id)

    def add_or_update_product(self, code: str, name: str, price: float, stock: int) -> None:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id FROM products WHERE code=?", (code,))
        if cur.fetchone() is None:
            cur.execute("INSERT INTO products(code,name,price,stock) VALUES(?,?,?,?)", (code, name, price, stock))
        else:
            cur.execute("UPDATE products SET name=?, price=?, stock=? WHERE code=?", (name, price, stock, code))
        conn.commit()
        conn.close()
