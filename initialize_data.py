#!/usr/bin/env python3
"""
Initialize Smart-Sells with sample data
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import logging
from dotenv import load_dotenv
from src.services.vector_service import VectorService
from src.data.sample_products import get_sample_products, get_sample_faqs

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def initialize_smart_sells():
    """Initialize Smart-Sells with sample products and FAQs"""
    try:
        logger.info("🚀 Initializing Smart-Sells with sample data...")
        
        # Initialize vector service
        logger.info("📊 Initializing Vector Service...")
        vector_service = VectorService()
        
        # Load sample products
        logger.info("🛍️ Loading sample products...")
        products = get_sample_products()
        
        products_added = 0
        for product in products:
            try:
                vector_service.add_product(product)
                products_added += 1
            except Exception as e:
                logger.error(f"Error adding product {product.name}: {e}")
        
        logger.info(f"✅ Added {products_added}/{len(products)} products")
        
        # Load sample FAQs
        logger.info("❓ Loading sample FAQs...")
        faqs = get_sample_faqs()
        
        faqs_added = 0
        for faq in faqs:
            try:
                vector_service.add_faq(
                    question=faq["question"],
                    answer=faq["answer"],
                    faq_id=faq["id"]
                )
                faqs_added += 1
            except Exception as e:
                logger.error(f"Error adding FAQ {faq['id']}: {e}")
        
        logger.info(f"✅ Added {faqs_added}/{len(faqs)} FAQs")
        
        # Get final stats
        stats = vector_service.get_collection_stats()
        
        logger.info("🎉 Smart-Sells initialization complete!")
        logger.info(f"📊 Final Statistics:")
        logger.info(f"   - Products in database: {stats.get('products_count', 0)}")
        logger.info(f"   - FAQs in database: {stats.get('faqs_count', 0)}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error during initialization: {e}")
        return False

def test_search():
    """Test the search functionality"""
    try:
        logger.info("🔍 Testing search functionality...")
        
        vector_service = VectorService()
        
        # Test product search
        test_queries = [
            "smartphone",
            "laptop", 
            "shoes",
            "headphones",
            "watch"
        ]
        
        for query in test_queries:
            results = vector_service.search_products(query, limit=3)
            logger.info(f"Search '{query}': Found {len(results)} results")
            
            if results:
                top_result = results[0]
                logger.info(f"   Top result: {top_result['name']} (score: {top_result['similarity_score']:.3f})")
        
        # Test FAQ search
        faq_queries = [
            "return policy",
            "delivery time", 
            "payment methods"
        ]
        
        for query in faq_queries:
            results = vector_service.search_faqs(query, limit=2)
            logger.info(f"FAQ search '{query}': Found {len(results)} results")
            
            if results:
                top_result = results[0]
                logger.info(f"   Top FAQ: {top_result['question'][:50]}... (score: {top_result['similarity_score']:.3f})")
        
        logger.info("✅ Search testing complete!")
        
    except Exception as e:
        logger.error(f"❌ Error during search testing: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("🛍️  SMART-SELLS INITIALIZATION  🛍️")
    print("=" * 60)
    
    # Initialize with sample data
    success = initialize_smart_sells()
    
    if success:
        print("\n" + "=" * 60)
        print("🔍  TESTING SEARCH FUNCTIONALITY  🔍")
        print("=" * 60)
        
        # Test search functionality
        test_search()
        
        print("\n" + "=" * 60)
        print("✅  SMART-SELLS READY TO USE!  ✅")
        print("=" * 60)
        print("\n📝 Next steps:")
        print("   1. Run: uv run python main.py")
        print("   2. Visit: http://localhost:8000")
        print("   3. Test the chat API at: http://localhost:8000/docs")
        print("   4. Try sample messages like:")
        print("      - 'Hello' (English)")
        print("      - 'হ্যালো' (Bengali)")
        print("      - 'show me smartphones'")
        print("      - 'স্মার্টফোন দেখান'")
        print("      - 'what is the price?'")
        print("      - 'delivery time?'")
    else:
        print("\n❌ Initialization failed! Check the logs above.")
        sys.exit(1)
