import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from typing import List
from src.models.schemas import Product, ProductImage
import uuid

def get_sample_products() -> List[Product]:
    """Generate 20 sample products with multiple images - gadgets and fashion focus"""
    
    products = []
    
    # GADGETS & ELECTRONICS (10 products)
    
    # 1. Samsung Galaxy S24 Ultra
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Samsung Galaxy S24 Ultra 256GB",
        description="Latest flagship smartphone with AI camera features, S Pen, 200MP camera, 6.8 inch Dynamic AMOLED display, Snapdragon 8 Gen 3",
        price=120000.0,
        category="smartphones",
        images=[
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/2401/gallery/bd-galaxy-s24-ultra-s928-sm-s928bzkcins-thumb-539573066", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/sm-s928bzkcins/gallery/bd-galaxy-s24-ultra-s928-sm-s928bzkcins-thumb-539573067", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/sm-s928bzkcins/gallery/bd-galaxy-s24-ultra-s928-sm-s928bzkcins-thumb-539573068", is_primary=False, order=2, image_type="detail")
        ],
        stock=15,
        tags=["android", "premium", "camera", "5g", "ai", "samsung", "smartphone"],
        variants={"colors": ["Titanium Black", "Titanium Gray", "Titanium Violet"], "storage": ["256GB", "512GB", "1TB"]}
    ))
    
    # 2. iPhone 15 Pro Max
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Apple iPhone 15 Pro Max 512GB",
        description="Apple's most advanced iPhone with titanium design, A17 Pro chip, Action Button, advanced camera system with 5x optical zoom",
        price=150000.0,
        category="smartphones",
        images=[
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/iphone-15-pro-max-naturaltitanium-pdp-image-position-1a", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/iphone-15-pro-max-naturaltitanium-pdp-image-position-2", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/iphone-15-pro-max-naturaltitanium-pdp-image-position-3", is_primary=False, order=2, image_type="detail")
        ],
        stock=8,
        tags=["ios", "premium", "titanium", "apple", "camera", "smartphone"],
        variants={"colors": ["Natural Titanium", "Blue Titanium", "White Titanium", "Black Titanium"], "storage": ["256GB", "512GB", "1TB"]}
    ))
    
    # 3. MacBook Air M3
    products.append(Product(
        id=str(uuid.uuid4()),
        name="MacBook Air 13-inch M3 Chip 512GB",
        description="Incredibly thin and light laptop with M3 chip, 13.6-inch Liquid Retina display, up to 18 hours battery life, perfect for professionals",
        price=140000.0,
        category="laptops",
        images=[
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/macbook-air-13-midnight-select-202402", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/macbook-air-13-midnight-select-202402?wid=2000", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/macbook-air-13-midnight-keyboard-202402", is_primary=False, order=2, image_type="detail")
        ],
        stock=12,
        tags=["laptop", "apple", "m3", "thin", "professional", "macbook"],
        variants={"colors": ["Midnight", "Silver", "Space Gray", "Starlight"], "memory": ["8GB", "16GB", "24GB"]}
    ))
    
    # 4. Sony WH-1000XM5 Headphones
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Sony WH-1000XM5 Wireless Noise Canceling Headphones",
        description="Industry-leading noise canceling with Auto NC Optimizer, crystal clear hands-free calling, up to 30-hour battery life",
        price=35000.0,
        category="audio",
        images=[
            ProductImage(url="https://m.media-amazon.com/images/I/51QeS0jO5dL._AC_SL1500_.jpg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://m.media-amazon.com/images/I/61m+bKfIx9L._AC_SL1500_.jpg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://m.media-amazon.com/images/I/61nSqQc2xYL._AC_SL1500_.jpg", is_primary=False, order=2, image_type="detail")
        ],
        stock=25,
        tags=["headphones", "wireless", "noise-canceling", "sony", "premium", "audio"],
        variants={"colors": ["Black", "Silver"]}
    ))
    
    # 5. iPad Pro 12.9 M2
    products.append(Product(
        id=str(uuid.uuid4()),
        name="iPad Pro 12.9-inch M2 Chip 256GB WiFi",
        description="Most advanced iPad with M2 chip, stunning 12.9-inch Liquid Retina XDR display, Apple Pencil support, perfect for creativity",
        price=110000.0,
        category="tablets",
        images=[
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/ipad-pro-12-select-wifi-spacegray-202210", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/ipad-pro-12-select-wifi-spacegray-202210_AV2", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/ipad-pro-12-select-wifi-spacegray-202210_AV3", is_primary=False, order=2, image_type="detail")
        ],
        stock=18,
        tags=["tablet", "ipad", "apple", "m2", "creative", "professional"],
        variants={"colors": ["Space Gray", "Silver"], "storage": ["128GB", "256GB", "512GB", "1TB", "2TB"]}
    ))
    
    # 6. Nintendo Switch OLED
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Nintendo Switch OLED Model Console",
        description="Enhanced gaming experience with vibrant 7-inch OLED screen, improved audio, 64GB internal storage, dock with wired LAN port",
        price=32000.0,
        category="gaming",
        images=[
            ProductImage(url="https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_auto/dpr_2.0/ncom/software/switch/70010000000025/7137262b5a64d921e193653f8aa0b722925abc5680380ca0e18a5cfd91697f58", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_auto/dpr_2.0/ncom/software/switch/70010000000025/c42553b4fd0312c31e70ec7468c6c9bccd739f340152644b119e9d5bd3596e2a", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_auto/dpr_2.0/ncom/software/switch/70010000000025/desc-2", is_primary=False, order=2, image_type="detail")
        ],
        stock=20,
        tags=["gaming", "nintendo", "console", "oled", "portable", "entertainment"],
        variants={"colors": ["White", "Neon Blue/Red"]}
    ))
    
    # 7. Apple Watch Series 9
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Apple Watch Series 9 GPS 45mm",
        description="Most advanced Apple Watch with S9 chip, Double Tap gesture, Precision Finding for iPhone, comprehensive health tracking",
        price=45000.0,
        category="wearables",
        images=[
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/watch-s9-45mm-silver-aluminum-sport-band-storm-blue", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/watch-s9-45mm-silver-aluminum-sport-band-storm-blue-2", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/watch-s9-45mm-silver-aluminum-sport-band-storm-blue-3", is_primary=False, order=2, image_type="detail")
        ],
        stock=30,
        tags=["smartwatch", "apple", "health", "fitness", "wearable"],
        variants={"case_material": ["Aluminum", "Stainless Steel"], "band": ["Sport Band", "Sport Loop", "Leather Link"]}
    ))
    
    # 8. Bose QuietComfort 45 Headphones
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Bose QuietComfort 45 Bluetooth Wireless Noise Cancelling Headphones",
        description="World-class noise cancelling in a comfortable, lightweight design with TriPort acoustic architecture for deep, clear sound",
        price=28000.0,
        category="audio",
        images=[
            ProductImage(url="https://assets.bose.com/content/dam/cloudassets/Bose_DAM/Web/consumer_electronics/global/headphones/qc45/product_silo_images/QC45_PDP_Ecom_CC_001.jpg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://assets.bose.com/content/dam/cloudassets/Bose_DAM/Web/consumer_electronics/global/headphones/qc45/product_silo_images/QC45_PDP_Ecom_CC_002.jpg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://assets.bose.com/content/dam/cloudassets/Bose_DAM/Web/consumer_electronics/global/headphones/qc45/product_silo_images/QC45_PDP_Ecom_CC_003.jpg", is_primary=False, order=2, image_type="detail")
        ],
        stock=22,
        tags=["headphones", "bose", "noise-canceling", "comfortable", "wireless"],
        variants={"colors": ["Black", "White Smoke"]}
    ))
    
    # 9. Samsung Galaxy Tab S9
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Samsung Galaxy Tab S9 11-inch 256GB WiFi",
        description="Premium Android tablet with Dynamic AMOLED 2X display, Snapdragon 8 Gen 2, S Pen included, perfect for productivity and creativity",
        price=75000.0,
        category="tablets",
        images=[
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/sm-x710nzaaxsg/gallery/bd-galaxy-tab-s9-wifi-x710-sm-x710nzaaxsg-thumb-537447827", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/sm-x710nzaaxsg/gallery/bd-galaxy-tab-s9-wifi-x710-sm-x710nzaaxsg-thumb-537447828", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://images.samsung.com/is/image/samsung/p6pim/bd/sm-x710nzaaxsg/gallery/bd-galaxy-tab-s9-wifi-x710-sm-x710nzaaxsg-thumb-537447829", is_primary=False, order=2, image_type="detail")
        ],
        stock=16,
        tags=["tablet", "samsung", "android", "s-pen", "productivity", "amoled"],
        variants={"colors": ["Graphite", "Beige", "Mint"], "storage": ["128GB", "256GB", "512GB"]}
    ))
    
    # 10. AirPods Pro (2nd Generation)
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Apple AirPods Pro (2nd Generation) with MagSafe Case",
        description="Pro-level Active Noise Cancellation, Adaptive Transparency, Personalized Spatial Audio, H2 chip for smarter noise cancellation",
        price=25000.0,
        category="audio",
        images=[
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/MQD83?wid=1144&hei=1144&fmt=jpeg&qlt=90", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/airpods-pro-2nd-gen-hero-202209", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://store.storeimages.cdn-apple.com/4982/as-images.apple.com/is/airpods-pro-2nd-gen-case-202209", is_primary=False, order=2, image_type="detail")
        ],
        stock=35,
        tags=["earphones", "apple", "wireless", "noise-canceling", "airpods", "pro"],
        variants={"case": ["Lightning", "MagSafe"]}
    ))
    
    # FASHION & LIFESTYLE (10 products)
    
    # 11. Nike Air Max 270
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Nike Air Max 270 Running Shoes",
        description="Comfortable lifestyle shoes with large Max Air heel unit, breathable mesh upper, modern silhouette for everyday wear",
        price=15000.0,
        category="footwear",
        images=[
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/skxnvy2ztgov8yestkay/air-max-270-mens-shoes-KkLcGR.png", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/ynrggn7s2r8tygdmgkgg/air-max-270-mens-shoes-KkLcGR.png", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/dd40rwejqpx5wc9jyznf/air-max-270-mens-shoes-KkLcGR.png", is_primary=False, order=2, image_type="detail")
        ],
        stock=40,
        tags=["shoes", "nike", "running", "air-max", "comfortable", "casual"],
        variants={"colors": ["Black/White", "Navy/Orange", "Gray/Red"], "sizes": ["7", "8", "9", "10", "11", "12"]}
    ))
    
    # 12. Adidas Ultraboost 22
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Adidas Ultraboost 22 Running Shoes",
        description="High-performance running shoes with responsive BOOST midsole, Primeknit upper, Continental rubber outsole for superior grip",
        price=18000.0,
        category="footwear",
        images=[
            ProductImage(url="https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/fbaf991a78bc4896a3e9ad7800abcec6_9366/Ultraboost_22_Shoes_Black_GZ0127_01_standard.jpg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/02a4e913725a469da7e0ad7800abced5_9366/Ultraboost_22_Shoes_Black_GZ0127_02_standard_hover.jpg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/8c9ca37e6cde4127aed2ad7800abcee0_9366/Ultraboost_22_Shoes_Black_GZ0127_03_standard.jpg", is_primary=False, order=2, image_type="detail")
        ],
        stock=28,
        tags=["shoes", "adidas", "running", "boost", "performance", "athletic"],
        variants={"colors": ["Core Black", "Cloud White", "Solar Red"], "sizes": ["7", "8", "9", "10", "11", "12"]}
    ))
    
    # 13. Aarong Handloom Cotton Panjabi
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Aarong Handloom Cotton Panjabi | আড়ং হ্যান্ডলুম কটন পাঞ্জাবি",
        description="Traditional Bengali handloom cotton panjabi, comfortable for everyday wear and special occasions | ঐতিহ্যবাহী বাংলা হ্যান্ডলুম কটন পাঞ্জাবি",
        price=2500.0,
        category="clothing",
        images=[
            ProductImage(url="https://www.aarong.com/media/catalog/product/cache/e4d64343b1bc593f1c5348fe05efa4a6/i/m/img_4943.jpg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://www.aarong.com/media/catalog/product/cache/e4d64343b1bc593f1c5348fe05efa4a6/i/m/img_4944.jpg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://www.aarong.com/media/catalog/product/cache/e4d64343b1bc593f1c5348fe05efa4a6/i/m/img_4945.jpg", is_primary=False, order=2, image_type="detail")
        ],
        stock=50,
        tags=["panjabi", "handloom", "cotton", "bengali", "traditional", "aarong", "clothing"],
        variants={"colors": ["White", "Cream", "Light Blue"], "sizes": ["M", "L", "XL", "XXL"]}
    ))
    
    # 14. Levi's 501 Original Jeans
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Levi's 501 Original Fit Jeans",
        description="Classic straight-fit jeans with the original riveted design, 100% cotton denim, timeless style for every occasion",
        price=7500.0,
        category="clothing",
        images=[
            ProductImage(url="https://lsco.scene7.com/is/image/lsco/005010000-front-pdp-lse", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://lsco.scene7.com/is/image/lsco/005010000-back-pdp-lse", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://lsco.scene7.com/is/image/lsco/005010000-detail-pdp-lse", is_primary=False, order=2, image_type="detail")
        ],
        stock=35,
        tags=["jeans", "denim", "levis", "classic", "cotton", "casual"],
        variants={"colors": ["Dark Blue", "Light Blue", "Black"], "sizes": ["28", "30", "32", "34", "36", "38"]}
    ))
    
    # 15. Uniqlo Heattech Ultra Warm Crew Neck T-Shirt
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Uniqlo Heattech Ultra Warm Crew Neck Long Sleeve T-Shirt",
        description="Revolutionary Heattech fabric generates heat from moisture, ultra-soft texture, perfect base layer for winter",
        price=1500.0,
        category="clothing",
        images=[
            ProductImage(url="https://www.uniqlo.com/jp/api/commerce/v5/ja/products/455359/images?imwidth=750", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://www.uniqlo.com/jp/api/commerce/v5/ja/products/455359/sub/images?imwidth=750", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://www.uniqlo.com/jp/api/commerce/v5/ja/products/455359/detail/images?imwidth=750", is_primary=False, order=2, image_type="detail")
        ],
        stock=60,
        tags=["t-shirt", "uniqlo", "heattech", "warm", "winter", "base-layer"],
        variants={"colors": ["Black", "White", "Gray", "Navy"], "sizes": ["S", "M", "L", "XL", "XXL"]}
    ))
    
    # 16. Ray-Ban Aviator Classic Sunglasses
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Ray-Ban Aviator Classic Sunglasses RB3025",
        description="Iconic aviator sunglasses with crystal lenses, lightweight metal frame, 100% UV protection, timeless design",
        price=12000.0,
        category="accessories",
        images=[
            ProductImage(url="https://assets.ray-ban.com/is/image/RayBan/8056597222983_shad_qt?$594_540$", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://assets.ray-ban.com/is/image/RayBan/8056597222983_shad_al?$594_540$", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://assets.ray-ban.com/is/image/RayBan/8056597222983_shad_rq?$594_540$", is_primary=False, order=2, image_type="detail")
        ],
        stock=25,
        tags=["sunglasses", "ray-ban", "aviator", "classic", "uv-protection", "accessories"],
        variants={"lens_colors": ["Green Classic G-15", "Brown Gradient", "Blue Gradient"], "frame_colors": ["Gold", "Silver", "Black"]}
    ))
    
    # 17. Casio G-Shock Digital Watch
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Casio G-Shock GA-2100-1A1 Carbon Core Guard Watch",
        description="Shock-resistant digital-analog watch with Carbon Core Guard structure, 200M water resistance, world time function",
        price=8500.0,
        category="accessories",
        images=[
            ProductImage(url="https://gshock.casio.com/content/casio/locales/intl/en/brands/gshock/products/timepieces/ga-2100/_jcr_content/root/responsivegrid/carousel_copy/item2.casiocoreimg.jpeg/1603369736136/ga-2100-1a1-1.jpeg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://gshock.casio.com/content/casio/locales/intl/en/brands/gshock/products/timepieces/ga-2100/_jcr_content/root/responsivegrid/carousel_copy/item3.casiocoreimg.jpeg/1603369736136/ga-2100-1a1-2.jpeg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://gshock.casio.com/content/casio/locales/intl/en/brands/gshock/products/timepieces/ga-2100/_jcr_content/root/responsivegrid/carousel_copy/item4.casiocoreimg.jpeg/1603369736136/ga-2100-1a1-3.jpeg", is_primary=False, order=2, image_type="detail")
        ],
        stock=30,
        tags=["watch", "casio", "g-shock", "digital", "shock-resistant", "sports"],
        variants={"colors": ["Black", "Blue", "Red", "White"]}
    ))
    
    # 18. Nike Dri-FIT Running T-Shirt
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Nike Dri-FIT Men's Running T-Shirt",
        description="Lightweight running shirt with Dri-FIT technology to help keep you dry and comfortable, reflective details for low-light visibility",
        price=2500.0,
        category="activewear",
        images=[
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/16a4b8f4-1b71-41b1-896d-0a8a7b05b7e9/dri-fit-run-division-mens-running-top-gGhbmJ.png", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/d42e5fec-77b0-4ab8-b1a4-5e3e4b3d0b9f/dri-fit-run-division-mens-running-top-gGhbmJ.png", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://static.nike.com/a/images/t_PDP_1728_v1/f_auto,q_auto:eco/f7b6e9b1-2a7c-4e3f-8c5d-1b2a3c4d5e6f/dri-fit-run-division-mens-running-top-gGhbmJ.png", is_primary=False, order=2, image_type="detail")
        ],
        stock=45,
        tags=["activewear", "nike", "running", "dri-fit", "sports", "moisture-wicking"],
        variants={"colors": ["Black", "Navy", "Gray", "White"], "sizes": ["S", "M", "L", "XL", "XXL"]}
    ))
    
    # 19. Fossil Grant Chronograph Leather Watch
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Fossil Grant Chronograph Dark Brown Leather Watch",
        description="Classic chronograph watch with Roman numeral dial, genuine leather strap, water-resistant to 50 meters, vintage-inspired design",
        price=15000.0,
        category="accessories",
        images=[
            ProductImage(url="https://fossil.scene7.com/is/image/FossilPartners/FS4813_main?$sfcc_fos_large$", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://fossil.scene7.com/is/image/FossilPartners/FS4813_model?$sfcc_fos_large$", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://fossil.scene7.com/is/image/FossilPartners/FS4813_detail?$sfcc_fos_large$", is_primary=False, order=2, image_type="detail")
        ],
        stock=20,
        tags=["watch", "fossil", "chronograph", "leather", "classic", "vintage"],
        variants={"strap_colors": ["Dark Brown", "Black", "Cognac"], "case_colors": ["Gold", "Silver"]}
    ))
    
    # 20. Converse Chuck Taylor All Star High Top
    products.append(Product(
        id=str(uuid.uuid4()),
        name="Converse Chuck Taylor All Star Classic High Top Sneakers",
        description="Iconic canvas sneakers with rubber toe cap, metal eyelets, All Star patch logo, timeless design since 1957",
        price=6500.0,
        category="footwear",
        images=[
            ProductImage(url="https://www.converse.com/dw/image/v2/BCZC_PRD/on/demandware.static/-/Sites-cnv-master-catalog/default/dw0c8b62fb/images/a_107/M9160_A_107X1.jpg", is_primary=True, order=0, image_type="product"),
            ProductImage(url="https://www.converse.com/dw/image/v2/BCZC_PRD/on/demandware.static/-/Sites-cnv-master-catalog/default/dw5ed8b8a1/images/a_107/M9160_A_107X2.jpg", is_primary=False, order=1, image_type="lifestyle"),
            ProductImage(url="https://www.converse.com/dw/image/v2/BCZC_PRD/on/demandware.static/-/Sites-cnv-master-catalog/default/dw2a8c9a3b/images/a_107/M9160_A_107X3.jpg", is_primary=False, order=2, image_type="detail")
        ],
        stock=50,
        tags=["sneakers", "converse", "chuck-taylor", "canvas", "classic", "casual"],
        variants={"colors": ["Black", "White", "Red", "Navy", "Pink"], "sizes": ["6", "7", "8", "9", "10", "11", "12"]}
    ))
    
    return products

def get_sample_faqs() -> List[dict]:
    """Generate comprehensive FAQ data for vector search"""
    return [
        {
            "id": "faq_001",
            "question": "What is your return policy? | রিটার্ন পলিসি কি?",
            "answer": "We offer 30-day returns on most items. Products must be in original condition with tags attached. Electronics have a 14-day return window. | আমরা বেশিরভাগ পণ্যের জন্য ৩০ দিনের রিটার্ন অফার করি। পণ্যগুলো অবশ্যই মূল অবস্থায় ট্যাগ সহ থাকতে হবে।"
        },
        {
            "id": "faq_002", 
            "question": "Do you offer cash on delivery? | ক্যাশ অন ডেলিভারি আছে?",
            "answer": "Yes, we offer cash on delivery for orders within Dhaka city and major urban areas. COD charges may apply for orders under 2000 BDT. | হ্যাঁ, ঢাকা শহর এবং প্রধান শহুরে এলাকায় অর্ডারের জন্য আমরা ক্যাশ অন ডেলিভারি অফার করি।"
        },
        {
            "id": "faq_003",
            "question": "How long does shipping take? | শিপিং কত সময় লাগে?",
            "answer": "Standard delivery takes 3-5 business days within Dhaka, 5-7 days nationwide. Express delivery available in 1-2 days for Dhaka. | ঢাকার মধ্যে স্ট্যান্ডার্ড ডেলিভারি ৩-৫ কার্যদিবস, সারাদেশে ৫-৭ দিন। ঢাকায় ১-২ দিনে এক্সপ্রেস ডেলিভারি পাওয়া যায়।"
        },
        {
            "id": "faq_004",
            "question": "Do you have warranty on electronics? | ইলেকট্রনিক্সে ওয়ারেন্টি আছে?",
            "answer": "Yes, all electronics come with manufacturer warranty. Smartphones: 1 year, Laptops: 1-2 years, Audio devices: 6 months to 1 year. Extended warranty available. | হ্যাঁ, সব ইলেকট্রনিক্স পণ্যে নির্মাতার ওয়ারেন্টি আছে। স্মার্টফোন: ১ বছর, ল্যাপটপ: ১-২ বছর।"
        },
        {
            "id": "faq_005",
            "question": "What payment methods do you accept? | কি কি পেমেন্ট মেথড গ্রহণ করেন?",
            "answer": "We accept bKash, Nagad, Rocket, bank transfers, credit/debit cards (Visa, MasterCard), and cash on delivery. | আমরা বিকাশ, নগদ, রকেট, ব্যাংক ট্রান্সফার, ক্রেডিট/ডেবিট কার্ড এবং ক্যাশ অন ডেলিভারি গ্রহণ করি।"
        },
        {
            "id": "faq_006",
            "question": "Can I track my order? | আমি কি আমার অর্ডার ট্র্যাক করতে পারি?",
            "answer": "Yes, you will receive SMS updates and can track your order through our website or mobile app using your order number. | হ্যাঁ, আপনি এসএমএস আপডেট পাবেন এবং আমাদের ওয়েবসাইট বা মোবাইল অ্যাপের মাধ্যমে অর্ডার ট্র্যাক করতে পারবেন।"
        },
        {
            "id": "faq_007",
            "question": "Do you have size exchange for clothing? | পোশাকের জন্য সাইজ এক্সচেঞ্জ আছে?",
            "answer": "Yes, we offer free size exchange within 7 days for clothing items. Product must be unworn with original tags. | হ্যাঁ, আমরা পোশাকের জন্য ৭ দিনের মধ্যে বিনামূল্যে সাইজ এক্সচেঞ্জ অফার করি।"
        },
        {
            "id": "faq_008",
            "question": "Are the products authentic? | পণ্যগুলো কি অরিজিনাল?",
            "answer": "Yes, all our products are 100% authentic and sourced directly from authorized dealers and brands. We provide authenticity guarantee. | হ্যাঁ, আমাদের সব পণ্য ১০০% অরিজিনাল এবং অনুমোদিত ডিলার ও ব্র্যান্ড থেকে সংগ্রহ করা।"
        }
    ]
