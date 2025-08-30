import sqlite3
import os
from typing import List, Dict, Any
from src.models.schemas import Product, ProductImage
from src.services.vector_service import VectorService

DB_PATH = os.path.join(os.path.dirname(__file__), '../../data/products.db')

class SQLiteProductService:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()
        self.vector_service = VectorService()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # Products table
        cursor.execute('''CREATE TABLE IF NOT EXISTS products (
            id TEXT PRIMARY KEY,
            name TEXT,
            description TEXT,
            price REAL,
            category TEXT,
            stock INTEGER,
            tags TEXT
        )''')
        # Product images table
        cursor.execute('''CREATE TABLE IF NOT EXISTS product_images (
            id TEXT PRIMARY KEY,
            product_id TEXT,
            url TEXT,
            alt_text TEXT,
            is_primary BOOLEAN,
            order_num INTEGER,
            image_type TEXT,
            FOREIGN KEY(product_id) REFERENCES products(id)
        )''')
        # FAQs table
        cursor.execute('''CREATE TABLE IF NOT EXISTS faqs (
            id TEXT PRIMARY KEY,
            question TEXT,
            answer TEXT
        )''')
        conn.commit()
        conn.close()

    def insert_product(self, product: Product):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''INSERT OR REPLACE INTO products (id, name, description, price, category, stock, tags)
            VALUES (?, ?, ?, ?, ?, ?, ?)''',
            (product.id, product.name, product.description, product.price, product.category, product.stock, ','.join(product.tags)))
        for img in product.images:
            cursor.execute('''INSERT OR REPLACE INTO product_images (id, product_id, url, alt_text, is_primary, order_num, image_type)
                VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (img.id, product.id, img.url, getattr(img, 'alt_text', ''), img.is_primary, img.order, img.image_type))
        conn.commit()
        conn.close()
        # Sync to vector DB
        self.vector_service.add_product(product)

    def insert_faq(self, faq: Dict[str, Any]):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''INSERT OR REPLACE INTO faqs (id, question, answer) VALUES (?, ?, ?)''',
            (faq['id'], faq['question'], faq['answer']))
        conn.commit()
        conn.close()
        # Sync to vector DB
        self.vector_service.add_faq(faq['question'], faq['answer'], faq['id'])

    def get_all_products(self) -> List[Product]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products')
        products_raw = cursor.fetchall()
        products = []
        for row in products_raw:
            product_id = row[0]
            cursor.execute('SELECT * FROM product_images WHERE product_id=?', (product_id,))
            images_raw = cursor.fetchall()
            images = [ProductImage(id=img[0], url=img[2], alt_text=img[3], is_primary=img[4], order=img[5], image_type=img[6]) for img in images_raw]
            products.append(Product(
                id=row[0], name=row[1], description=row[2], price=row[3], category=row[4], stock=row[5], tags=row[6].split(','), images=images
            ))
        conn.close()
        return products

    def get_all_faqs(self) -> List[Dict[str, Any]]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM faqs')
        faqs_raw = cursor.fetchall()
        faqs = [{'id': row[0], 'question': row[1], 'answer': row[2]} for row in faqs_raw]
        conn.close()
        return faqs

    def sync_all_to_vector(self):
        # Sync all products
        for product in self.get_all_products():
            self.vector_service.add_product(product)
        # Sync all FAQs
        for faq in self.get_all_faqs():
            self.vector_service.add_faq(faq['question'], faq['answer'], faq['id'])
