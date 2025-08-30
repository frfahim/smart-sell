
import sys
import os
# Ensure src is in sys.path for imports
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '../../'))
SRC_PATH = os.path.join(PROJECT_ROOT, 'src')
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from src.data.sample_products import get_sample_products, get_sample_faqs
from src.services.sqlite_product_service import SQLiteProductService


def import_from_json(json_path, service):
    import json
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    products = data.get('products', [])
    faqs = data.get('faqs', [])
    from src.models.schemas import Product, ProductImage
    import uuid
    print(f"Importing {len(products)} products from JSON...")
    for product_dict in products:
        # Convert images list of dicts/strings to ProductImage objects if needed
        images = []
        for img in product_dict.get('images', []):
            img_data = img if isinstance(img, dict) else {"url": img, "is_primary": True, "order": 0, "image_type": "product"}
            # Assign a UUID if id is missing or None
            img_id = img_data.get('id')
            if not img_id:
                img_data['id'] = str(uuid.uuid4())
            images.append(ProductImage(**img_data))
        # Assign a UUID if id is missing or None
        product_id = product_dict.get('id')
        if not product_id:
            product_id = str(uuid.uuid4())
        # Build Product object
        product_obj = Product(
            id=product_id,
            name=product_dict.get('name'),
            description=product_dict.get('description'),
            price=product_dict.get('price'),
            category=product_dict.get('category'),
            images=images,
            stock=product_dict.get('stock', 0),
            tags=product_dict.get('tags', []),
            variants=product_dict.get('variants', {})
        )
        service.insert_product(product_obj)
    print(f"Imported {len(products)} products from JSON.")
    print(f"Importing {len(faqs)} FAQs from JSON...")
    for faq in faqs:
        # Assign a UUID if id is missing or None
        if 'id' not in faq or not faq['id']:
            faq['id'] = str(uuid.uuid4())
        service.insert_faq(faq)
    print(f"Imported {len(faqs)} FAQs from JSON.")

if __name__ == "__main__":
    service = SQLiteProductService()
    if len(sys.argv) > 1 and sys.argv[1].endswith('.json'):
        json_path = sys.argv[1]
        import_from_json(json_path, service)
    else:
        print("Importing sample products...")
        products = get_sample_products()
        for product in products:
            service.insert_product(product)
        print(f"Imported {len(products)} products.")

        print("Importing sample FAQs...")
        faqs = get_sample_faqs()
        for faq in faqs:
            service.insert_faq(faq)
        print(f"Imported {len(faqs)} FAQs.")

    print("All sample data imported to SQLite and synced to ChromaDB!")
