#!/usr/bin/env python3
"""
Compare different embedding approaches for Smart-Sells
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import time
import logging
from src.services.vector_service import VectorService

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_embedding_performance():
    """Test and compare different embedding approaches"""
    
    test_queries = [
        "smartphone with good camera",
        "স্মার্টফোন ভাল ক্যামেরা সহ",  # Bengali
        "laptop for programming", 
        "headphones noise canceling",
        "Punjabi traditional wear",
        "জিন্স প্যান্ট",  # Bengali for jeans
        "return policy information",
        "delivery time Dhaka"
    ]
    
    print("🔍 Testing Embedding Performance Comparison")
    print("=" * 60)
    
    try:
        # Initialize vector service with LangChain embeddings
        print("🚀 Initializing Vector Service with LangChain...")
        vector_service = VectorService(use_openai=True)  # Will fallback to HuggingFace if no OpenAI key
        
        print(f"📊 Embedding Type: {vector_service.embedding_type}")
        print("=" * 60)
        
        total_time = 0
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{i}. Testing: '{query}'")
            
            # Time the embedding generation
            start_time = time.time()
            embedding = vector_service.embed_text(query)
            embedding_time = time.time() - start_time
            
            total_time += embedding_time
            
            # Test search functionality
            start_time = time.time()
            if "policy" in query.lower() or "delivery" in query.lower():
                results = vector_service.search_faqs(query, limit=2)
                result_type = "FAQs"
            else:
                results = vector_service.search_products(query, limit=3)
                result_type = "Products"
            search_time = time.time() - start_time
            
            print(f"   ⏱️  Embedding time: {embedding_time:.3f}s")
            print(f"   🔍 Search time: {search_time:.3f}s")
            print(f"   📊 Embedding dimension: {len(embedding)}")
            print(f"   📝 Found {len(results)} {result_type}")
            
            if results:
                top_result = results[0]
                if result_type == "Products":
                    print(f"   🏆 Top result: {top_result['name']} (score: {top_result['similarity_score']:.3f})")
                else:
                    print(f"   🏆 Top result: {top_result['question'][:50]}... (score: {top_result['similarity_score']:.3f})")
        
        print("\n" + "=" * 60)
        print(f"📊 Performance Summary:")
        print(f"   Total embedding time: {total_time:.3f}s")
        print(f"   Average per query: {total_time/len(test_queries):.3f}s")
        print(f"   Embedding type: {vector_service.embedding_type}")
        print(f"   Embedding dimension: {len(embedding)}")
        
        # Get collection stats
        stats = vector_service.get_collection_stats()
        print(f"   Products in database: {stats['products_count']}")
        print(f"   FAQs in database: {stats['faqs_count']}")
        
        print("\n✅ Embedding comparison test completed!")
        
    except Exception as e:
        logger.error(f"❌ Error during testing: {e}")
        return False

def compare_embedding_approaches():
    """Compare different embedding approaches"""
    
    print("\n🆚 Embedding Approaches Comparison")
    print("=" * 60)
    
    comparison_data = [
        {
            "Approach": "Current (Sentence Transformers)",
            "Quality": "⭐⭐⭐⭐",
            "Speed": "Fast (Local)",
            "Cost": "Free",
            "Multilingual": "Good",
            "LangChain": "Manual",
            "Dimension": "384"
        },
        {
            "Approach": "OpenAI Embeddings (LangChain)",
            "Quality": "⭐⭐⭐⭐⭐",
            "Speed": "Medium (API)",
            "Cost": "$0.0001/1K tokens",
            "Multilingual": "Excellent",
            "LangChain": "Native",
            "Dimension": "1536"
        },
        {
            "Approach": "HuggingFace (LangChain)",
            "Quality": "⭐⭐⭐⭐",
            "Speed": "Fast (Local)",
            "Cost": "Free",
            "Multilingual": "Good",
            "LangChain": "Native",
            "Dimension": "384"
        },
        {
            "Approach": "HuggingFace Instruct (LangChain)",
            "Quality": "⭐⭐⭐⭐⭐",
            "Speed": "Slower (Large)",
            "Cost": "Free",
            "Multilingual": "Excellent",
            "LangChain": "Native",
            "Dimension": "768"
        }
    ]
    
    # Print comparison table
    headers = list(comparison_data[0].keys())
    
    # Print header
    row_format = "{:<35} {:<8} {:<15} {:<18} {:<12} {:<10} {:<10}"
    print(row_format.format(*headers))
    print("-" * 120)
    
    # Print data rows
    for data in comparison_data:
        print(row_format.format(*[data[header] for header in headers]))
    
    print("\n🎯 Recommendations:")
    print("   • For Production: OpenAI Embeddings (best quality)")
    print("   • For Development: HuggingFace (free, good quality)")
    print("   • For Large Scale: HuggingFace Instruct (best free option)")
    print("   • Current Setup: Already optimized with smart fallback!")

if __name__ == "__main__":
    print("🛍️ Smart-Sells Embedding Performance Test")
    print("=" * 60)
    
    test_embedding_performance()
    compare_embedding_approaches()
    
    print("\n🎉 All tests completed!")
