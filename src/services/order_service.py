import sqlite3
import os
import uuid
import time

DB_PATH = os.path.join(os.path.dirname(__file__), '../../data/orders.db')


class OrderService:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._ensure_schema()

    def _ensure_schema(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id TEXT PRIMARY KEY,
                customer_name TEXT,
                customer_mobile TEXT,
                customer_address TEXT,
                product_ids TEXT,
                timestamp INTEGER
            )
        ''')
        conn.commit()
        conn.close()

    def create_order(self, customer_name, customer_mobile, customer_address, product_ids):
        order_id = f"ORD-{str(uuid.uuid4())[:8].upper()}"
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            INSERT INTO orders (id, customer_name, customer_mobile, customer_address, product_ids, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (order_id, customer_name, customer_mobile, customer_address, ','.join(product_ids), int(time.time())))
        conn.commit()
        conn.close()
        return order_id

    def get_order(self, order_id):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('SELECT * FROM orders WHERE id = ?', (order_id,))
        order = c.fetchone()
        conn.close()
        return order
