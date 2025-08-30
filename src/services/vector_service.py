import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from typing import List, Dict, Any, Optional
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from src.models.schemas import Product, ProductImage
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VectorService:
    def __init__(self, persist_directory: str = "./data/chroma"):
        """Initialize vector service with LangChain Chroma and OpenAI embeddings"""
        self.persist_directory = persist_directory
        os.makedirs(persist_directory, exist_ok=True)
        
        try:
            # Initialize OpenAI embeddings
            logger.info("Loading OpenAI embeddings...")
            if not os.getenv("OPENAI_API_KEY"):
                raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY environment variable.")
            
            self.embeddings = OpenAIEmbeddings(
                model="text-embedding-3-small",
                show_progress_bar=True
            )
            logger.info("OpenAI embeddings loaded successfully")
            
            # Initialize Chroma vector stores
            self.products_vectorstore = Chroma(
                collection_name="products",
                embedding_function=self.embeddings,
                persist_directory=persist_directory
            )
            
            self.faqs_vectorstore = Chroma(
                collection_name="faqs", 
                embedding_function=self.embeddings,
                persist_directory=persist_directory
            )
            
            # Get collection stats
            products_count = len(self.products_vectorstore.get()['ids'])
            faqs_count = len(self.faqs_vectorstore.get()['ids'])
            
            logger.info(f"Vector service initialized with {products_count} products and {faqs_count} FAQs")
            
        except Exception as e:
            logger.error(f"Error initializing vector service: {e}")
            raise
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for text using OpenAI embeddings"""
        try:
            embedding = self.embeddings.embed_query(text)
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return []
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple documents (batch processing)"""
        try:
            embeddings = self.embeddings.embed_documents(texts)
            return embeddings
        except Exception as e:
            logger.error(f"Error generating document embeddings: {e}")
            return []
    
    def add_product(self, product: Product):
        """Add product to vector database using LangChain Chroma"""
        try:
            # Create searchable text from product info
            searchable_text = f"{product.name} {product.description} {' '.join(product.tags)} {product.category}"
            
            # Prepare metadata
            metadata = {
                "id": product.id,
                "name": product.name,
                "description": product.description,
                "price": product.price,
                "category": product.category,
                "primary_image": product.primary_image.url if product.primary_image else "",
                "stock": product.stock,
                "tags": ",".join(product.tags),
                "image_count": len(product.images)
            }
            
            # Create Document object for LangChain
            document = Document(
                page_content=searchable_text,
                metadata=metadata
            )
            
            # Check if product already exists
            existing_docs = self.products_vectorstore.get(ids=[product.id])
            if existing_docs['ids']:
                logger.info(f"Product {product.id} already exists, skipping...")
                return
            
            # Add to vector store
            self.products_vectorstore.add_documents([document], ids=[product.id])
            
            logger.info(f"Added product: {product.name}")
            
        except Exception as e:
            logger.error(f"Error adding product {product.id}: {e}")
    
    def search_products(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Search products using vector similarity with LangChain Chroma"""
        try:
            # Use LangChain Chroma similarity search with scores
            results = self.products_vectorstore.similarity_search_with_score(
                query=query,
                k=limit
            )
            
            products = []
            for doc, score in results:
                metadata = doc.metadata
                product_data = {
                    "id": metadata.get("id"),
                    "name": metadata.get("name"),
                    "description": metadata.get("description"),
                    "price": metadata.get("price"),
                    "category": metadata.get("category"),
                    "primary_image": metadata.get("primary_image", ""),
                    "stock": metadata.get("stock", 0),
                    "tags": metadata.get("tags", "").split(",") if metadata.get("tags") else [],
                    "similarity_score": 1 - score,  # Convert distance to similarity
                    "image_count": metadata.get("image_count", 1)
                }
                products.append(product_data)
            
            logger.info(f"Found {len(products)} products for query: {query}")
            return products
            
        except Exception as e:
            logger.error(f"Error searching products: {e}")
            return []
    
    def add_faq(self, question: str, answer: str, faq_id: str):
        """Add FAQ to vector database using LangChain Chroma"""
        try:
            # Create searchable text combining question and answer
            searchable_text = f"{question} {answer}"
            
            # Prepare metadata
            metadata = {
                "id": faq_id,
                "question": question,
                "answer": answer
            }
            
            # Create Document object
            document = Document(
                page_content=searchable_text,
                metadata=metadata
            )
            
            # Check if FAQ already exists
            existing_docs = self.faqs_vectorstore.get(ids=[faq_id])
            if existing_docs['ids']:
                logger.info(f"FAQ {faq_id} already exists, skipping...")
                return
            
            # Add to vector store
            self.faqs_vectorstore.add_documents([document], ids=[faq_id])
            
            logger.info(f"Added FAQ: {faq_id}")
            
        except Exception as e:
            logger.error(f"Error adding FAQ {faq_id}: {e}")
    
    def search_faqs(self, query: str, limit: int = 3) -> List[Dict[str, Any]]:
        """Search FAQs using vector similarity with LangChain Chroma"""
        try:
            # Use LangChain Chroma similarity search with scores
            results = self.faqs_vectorstore.similarity_search_with_score(
                query=query,
                k=limit
            )
            
            faqs = []
            for doc, score in results:
                metadata = doc.metadata
                faqs.append({
                    "id": metadata.get("id"),
                    "question": metadata.get("question"),
                    "answer": metadata.get("answer"),
                    "similarity_score": 1 - score  # Convert distance to similarity
                })
            
            logger.info(f"Found {len(faqs)} FAQs for query: {query}")
            return faqs
            
        except Exception as e:
            logger.error(f"Error searching FAQs: {e}")
            return []
    
    def get_products_by_category(self, category: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get products by category"""
        try:
            # Use category as search query
            return self.search_products(f"category:{category}", limit)
        except Exception as e:
            logger.error(f"Error getting products by category {category}: {e}")
            return []
    
    def get_collection_stats(self) -> Dict[str, int]:
        """Get statistics about the collections"""
        try:
            products_count = len(self.products_vectorstore.get()['ids'])
            faqs_count = len(self.faqs_vectorstore.get()['ids'])
            
            return {
                "products_count": products_count,
                "faqs_count": faqs_count
            }
        except Exception as e:
            logger.error(f"Error getting collection stats: {e}")
            return {"products_count": 0, "faqs_count": 0}
