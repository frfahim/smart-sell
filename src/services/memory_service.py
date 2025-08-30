import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import json
import sqlite3
import logging
from src.models.schemas import Memory, ChatMessage, Customer

logger = logging.getLogger(__name__)

class MemoryService:
    def __init__(self, db_path: str = "./data/memory.db"):
        """Initialize memory service with SQLite database"""
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_db()
    
    def _init_db(self):
        """Initialize SQLite database for memory storage"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Short-term memory (recent chats)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS short_term_memory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id TEXT NOT NULL,
                    message TEXT NOT NULL,
                    response TEXT,
                    intent TEXT,
                    confidence REAL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    metadata TEXT,
                    language TEXT
                )
            """)
            
            # Long-term memory (preferences, purchase history)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS long_term_memory (
                    customer_id TEXT PRIMARY KEY,
                    preferences TEXT,
                    purchase_history TEXT,
                    interaction_summary TEXT,
                    favorite_categories TEXT,
                    budget_range TEXT,
                    language_preference TEXT,
                    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Unanswered queries tracking
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS unanswered_queries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id TEXT NOT NULL,
                    query TEXT NOT NULL,
                    intent TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    is_resolved BOOLEAN DEFAULT FALSE,
                    resolution_method TEXT,
                    similarity_score REAL,
                    assigned_to TEXT
                )
            """)
            
            # Customer sessions
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customer_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id TEXT NOT NULL,
                    session_start DATETIME DEFAULT CURRENT_TIMESTAMP,
                    session_end DATETIME,
                    total_interactions INTEGER DEFAULT 0,
                    resolved_queries INTEGER DEFAULT 0,
                    satisfaction_score REAL
                )
            """)
            
            conn.commit()
            conn.close()
            logger.info("Memory database initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing memory database: {e}")
            raise
    
    def add_short_term_memory(self, customer_id: str, message: str, response: str, 
                             intent: str, confidence: float = 0.0, 
                             metadata: Dict[str, Any] = None, language: str = "en"):
        """Add to short-term memory (recent chat history)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO short_term_memory 
                (customer_id, message, response, intent, confidence, metadata, language)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (customer_id, message, response, intent, confidence, 
                  json.dumps(metadata or {}), language))
            
            # Keep only last 50 interactions per customer to manage storage
            cursor.execute("""
                DELETE FROM short_term_memory 
                WHERE customer_id = ? AND id NOT IN (
                    SELECT id FROM short_term_memory 
                    WHERE customer_id = ? 
                    ORDER BY timestamp DESC 
                    LIMIT 50
                )
            """, (customer_id, customer_id))
            
            conn.commit()
            conn.close()
            logger.info(f"Added short-term memory for customer {customer_id}")
            
        except Exception as e:
            logger.error(f"Error adding short-term memory: {e}")
    
    def get_short_term_memory(self, customer_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent chat history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT message, response, intent, confidence, timestamp, metadata, language
                FROM short_term_memory 
                WHERE customer_id = ?
                ORDER BY timestamp DESC
                LIMIT ?
            """, (customer_id, limit))
            
            results = []
            for row in cursor.fetchall():
                results.append({
                    'message': row[0],
                    'response': row[1],
                    'intent': row[2],
                    'confidence': row[3] or 0.0,
                    'timestamp': row[4],
                    'metadata': json.loads(row[5] or '{}'),
                    'language': row[6] or 'en'
                })
            
            conn.close()
            return results
            
        except Exception as e:
            logger.error(f"Error getting short-term memory: {e}")
            return []
    
    def update_long_term_memory(self, customer_id: str, 
                               preferences: Dict[str, Any] = None, 
                               purchase_history: List[Dict[str, Any]] = None,
                               interaction_summary: str = None,
                               language_preference: str = None):
        """Update long-term memory (preferences, purchase history)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get existing data
            cursor.execute("""
                SELECT preferences, purchase_history, interaction_summary, 
                       favorite_categories, budget_range, language_preference
                FROM long_term_memory WHERE customer_id = ?
            """, (customer_id,))
            existing = cursor.fetchone()
            
            if existing:
                # Update existing record
                existing_prefs = json.loads(existing[0] or '{}')
                existing_purchases = json.loads(existing[1] or '[]')
                existing_summary = existing[2] or ""
                existing_categories = existing[3] or ""
                existing_budget = existing[4] or ""
                existing_lang = existing[5] or "en"
                
                if preferences:
                    existing_prefs.update(preferences)
                if purchase_history:
                    existing_purchases.extend(purchase_history)
                if interaction_summary:
                    existing_summary = interaction_summary
                if language_preference:
                    existing_lang = language_preference
                
                cursor.execute("""
                    UPDATE long_term_memory 
                    SET preferences = ?, purchase_history = ?, interaction_summary = ?,
                        language_preference = ?, last_updated = CURRENT_TIMESTAMP
                    WHERE customer_id = ?
                """, (json.dumps(existing_prefs), json.dumps(existing_purchases), 
                      existing_summary, existing_lang, customer_id))
            else:
                # Create new record
                cursor.execute("""
                    INSERT INTO long_term_memory 
                    (customer_id, preferences, purchase_history, interaction_summary, language_preference)
                    VALUES (?, ?, ?, ?, ?)
                """, (customer_id, json.dumps(preferences or {}), 
                      json.dumps(purchase_history or []), 
                      interaction_summary or "", language_preference or "en"))
            
            conn.commit()
            conn.close()
            logger.info(f"Updated long-term memory for customer {customer_id}")
            
        except Exception as e:
            logger.error(f"Error updating long-term memory: {e}")
    
    def get_long_term_memory(self, customer_id: str) -> Dict[str, Any]:
        """Get customer preferences and history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT preferences, purchase_history, interaction_summary,
                       favorite_categories, budget_range, language_preference
                FROM long_term_memory 
                WHERE customer_id = ?
            """, (customer_id,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    'preferences': json.loads(result[0] or '{}'),
                    'purchase_history': json.loads(result[1] or '[]'),
                    'interaction_summary': result[2] or '',
                    'favorite_categories': result[3] or '',
                    'budget_range': result[4] or '',
                    'language_preference': result[5] or 'en'
                }
            return {
                'preferences': {}, 
                'purchase_history': [], 
                'interaction_summary': '',
                'favorite_categories': '',
                'budget_range': '',
                'language_preference': 'en'
            }
            
        except Exception as e:
            logger.error(f"Error getting long-term memory: {e}")
            return {}
    
    def add_unanswered_query(self, customer_id: str, query: str, intent: str = "unknown"):
        """Track unanswered customer queries"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO unanswered_queries (customer_id, query, intent)
                VALUES (?, ?, ?)
            """, (customer_id, query, intent))
            
            conn.commit()
            conn.close()
            logger.info(f"Added unanswered query for customer {customer_id}")
            
        except Exception as e:
            logger.error(f"Error adding unanswered query: {e}")
    
    def get_unanswered_queries(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get all unresolved queries for admin review"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, customer_id, query, intent, timestamp, assigned_to
                FROM unanswered_queries 
                WHERE is_resolved = FALSE
                ORDER BY timestamp DESC
                LIMIT ?
            """, (limit,))
            
            results = []
            for row in cursor.fetchall():
                results.append({
                    'id': row[0],
                    'customer_id': row[1],
                    'query': row[2],
                    'intent': row[3],
                    'timestamp': row[4],
                    'assigned_to': row[5]
                })
            
            conn.close()
            return results
            
        except Exception as e:
            logger.error(f"Error getting unanswered queries: {e}")
            return []
    
    def resolve_query(self, query_id: int, resolution_method: str = "manual"):
        """Mark a query as resolved"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                UPDATE unanswered_queries 
                SET is_resolved = TRUE, resolution_method = ?
                WHERE id = ?
            """, (resolution_method, query_id))
            
            conn.commit()
            conn.close()
            logger.info(f"Resolved query {query_id}")
            
        except Exception as e:
            logger.error(f"Error resolving query: {e}")
    
    def get_memory_context(self, customer_id: str, include_history: int = 5) -> str:
        """Get formatted memory context for LLM"""
        try:
            short_term = self.get_short_term_memory(customer_id, include_history)
            long_term = self.get_long_term_memory(customer_id)
            
            context = f"Customer ID: {customer_id}\n\n"
            
            # Add language preference
            if long_term.get('language_preference'):
                context += f"Preferred Language: {long_term['language_preference']}\n"
            
            # Add customer preferences
            if long_term.get('preferences'):
                context += f"Customer Preferences: {json.dumps(long_term['preferences'], indent=2)}\n\n"
            
            # Add favorite categories and budget
            if long_term.get('favorite_categories'):
                context += f"Favorite Categories: {long_term['favorite_categories']}\n"
            
            if long_term.get('budget_range'):
                context += f"Budget Range: {long_term['budget_range']}\n"
            
            # Add recent conversation
            if short_term:
                context += "\nRecent Conversation:\n"
                for interaction in reversed(short_term):  # Show chronologically
                    context += f"Customer: {interaction['message']}\n"
                    if interaction['response']:
                        context += f"Assistant: {interaction['response']}\n"
                    context += f"Intent: {interaction['intent']} (confidence: {interaction['confidence']:.2f})\n\n"
            
            # Add interaction summary
            if long_term.get('interaction_summary'):
                context += f"Interaction Summary: {long_term['interaction_summary']}\n"
            
            return context
            
        except Exception as e:
            logger.error(f"Error getting memory context: {e}")
            return f"Customer ID: {customer_id}\n"
    
    def start_session(self, customer_id: str) -> int:
        """Start a new customer session"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO customer_sessions (customer_id)
                VALUES (?)
            """, (customer_id,))
            
            session_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            logger.info(f"Started session {session_id} for customer {customer_id}")
            return session_id
            
        except Exception as e:
            logger.error(f"Error starting session: {e}")
            return 0
    
    def end_session(self, session_id: int, satisfaction_score: float = None):
        """End a customer session"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                UPDATE customer_sessions 
                SET session_end = CURRENT_TIMESTAMP, satisfaction_score = ?
                WHERE id = ?
            """, (satisfaction_score, session_id))
            
            conn.commit()
            conn.close()
            logger.info(f"Ended session {session_id}")
            
        except Exception as e:
            logger.error(f"Error ending session: {e}")
    
    def get_customer_stats(self, customer_id: str) -> Dict[str, Any]:
        """Get customer statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get interaction count
            cursor.execute("""
                SELECT COUNT(*) FROM short_term_memory WHERE customer_id = ?
            """, (customer_id,))
            interaction_count = cursor.fetchone()[0] or 0
            
            # Get session stats
            cursor.execute("""
                SELECT COUNT(*), AVG(satisfaction_score) 
                FROM customer_sessions WHERE customer_id = ?
            """, (customer_id,))
            session_stats = cursor.fetchone()
            session_count = session_stats[0] or 0
            avg_satisfaction = session_stats[1] or 0
            
            # Get unresolved queries count
            cursor.execute("""
                SELECT COUNT(*) FROM unanswered_queries 
                WHERE customer_id = ? AND is_resolved = FALSE
            """, (customer_id,))
            unresolved_count = cursor.fetchone()[0] or 0
            
            conn.close()
            
            return {
                'total_interactions': interaction_count,
                'total_sessions': session_count,
                'average_satisfaction': round(avg_satisfaction, 2),
                'unresolved_queries': unresolved_count
            }
            
        except Exception as e:
            logger.error(f"Error getting customer stats: {e}")
            return {}
    
    def get_system_stats(self) -> Dict[str, Any]:
        """Get overall system statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Total interactions
            cursor.execute("SELECT COUNT(*) FROM short_term_memory")
            total_interactions = cursor.fetchone()[0] or 0
            
            # Unique customers
            cursor.execute("SELECT COUNT(DISTINCT customer_id) FROM short_term_memory")
            unique_customers = cursor.fetchone()[0] or 0
            
            # Intent breakdown
            cursor.execute("""
                SELECT intent, COUNT(*) as count
                FROM short_term_memory 
                WHERE intent IS NOT NULL
                GROUP BY intent 
                ORDER BY count DESC 
                LIMIT 5
            """)
            intent_breakdown = [{"intent": row[0], "count": row[1]} for row in cursor.fetchall()]
            
            # Unanswered queries count
            cursor.execute("SELECT COUNT(*) FROM unanswered_queries WHERE is_resolved = FALSE")
            unanswered_count = cursor.fetchone()[0] or 0
            
            conn.close()
            
            return {
                'total_interactions': total_interactions,
                'unique_customers': unique_customers,
                'intent_breakdown': intent_breakdown,
                'unanswered_count': unanswered_count
            }
            
        except Exception as e:
            logger.error(f"Error getting system stats: {e}")
            return {
                'total_interactions': 0,
                'unique_customers': 0,
                'intent_breakdown': [],
                'unanswered_count': 0
            }
