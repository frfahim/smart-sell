"""
Enhanced Smart Sales Agent with LangChain Integration
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from typing import List, Dict, Any, Optional
import uuid
import logging
from datetime import datetime

from src.models.schemas import Language
from src.services.intent_service import IntentService
from src.services.vector_service import VectorService
from src.services.memory_service import MemoryService
from src.services.llm_service import LLMService

logger = logging.getLogger(__name__)

class SmartSalesAgent:
    def __init__(self):
        """Initialize the Smart Sales Agent with all services including LangChain"""
        try:
            logger.info("Initializing Smart Sales Agent...")
            
            # Initialize core services
            self.intent_service = IntentService()
            self.vector_service = VectorService()
            self.memory_service = MemoryService()
            self.llm_service = LLMService()
            
            # Try to initialize LangChain service
            try:
                from src.services.langchain_service import LangChainService
                self.langchain_service = LangChainService()
                self.use_langchain = True
                logger.info("✅ LangChain service initialized successfully")
            except Exception as e:
                logger.warning(f"⚠️ LangChain service failed to initialize: {e}")
                logger.warning("Falling back to rule-based processing")
                self.langchain_service = None
                self.use_langchain = False
            
            # Track active sessions
            self.active_sessions: Dict[str, int] = {}
            
            logger.info("✅ Smart Sales Agent initialized successfully")
            
        except Exception as e:
            logger.error(f"❌ Error initializing Smart Sales Agent: {e}")
            raise
    
    async def process_message(self, customer_id: str, message: str, 
                       language: str = "auto") -> Dict[str, Any]:
        """Main method to process incoming customer messages with LangChain integration"""
        try:
            # Convert language string to Language enum
            if language == "auto":
                detected_lang = self._detect_language(message)
            else:
                lang_map = {"en": Language.ENGLISH, "bn": Language.BENGALI, "mix": Language.MIXED}
                detected_lang = lang_map.get(language, Language.ENGLISH)
            
            # Try LangChain processing first
            if self.use_langchain and self.langchain_service:
                try:
                    logger.info(f"🤖 Processing message with LangChain: {message[:50]}...")
                    
                    response_data = await self.langchain_service.process_message_with_langchain(
                        customer_id=customer_id,
                        message=message,
                        language=detected_lang
                    )
                    
                    # Add session tracking
                    session_id = str(uuid.uuid4())
                    self.active_sessions[customer_id] = self.active_sessions.get(customer_id, 0) + 1
                    
                    logger.info(f"✅ LangChain processing completed successfully")
                    
                    return {
                        "response": response_data['response'],
                        "intent": response_data['intent'],
                        "products": response_data.get('products', []),
                        "suggestions": response_data.get('suggestions', []),
                        "session_id": session_id,
                        "customer_id": customer_id,
                        "language": detected_lang.value,
                        "processing_method": "langchain",
                        "token_usage": response_data.get('token_usage', {})
                    }
                    
                except Exception as e:
                    logger.error(f"❌ LangChain processing failed: {e}")
                    logger.info("🔄 Falling back to rule-based processing")
                    # Fall through to rule-based processing
            
            # Fallback to rule-based processing
            logger.info(f"📝 Processing message with rule-based system: {message[:50]}...")
            
            # Get customer memory context
            customer_memory = self.memory_service.get_short_term_memory(customer_id)
            customer_preferences = self.memory_service.get_long_term_memory(customer_id)
            
            # Classify intent - using identify_intent method
            from src.models.schemas import ChatMessage, MessageSource
            
            chat_message = ChatMessage(
                id=str(uuid.uuid4()),
                customer_id=customer_id,
                message=message,
                source=MessageSource.API_SIMULATION,
                language=detected_lang,
                timestamp=datetime.now()
            )
            
            context_str = ""
            if customer_memory:
                context_str = ". ".join([msg.get('message', '') for msg in customer_memory[-3:]])
            
            intent_result = self.intent_service.identify_intent(chat_message, context_str)
            
            # Convert Intent object to dict format
            intent = {
                'type': intent_result.type.value,
                'confidence': intent_result.confidence,
                'entities': intent_result.entities
            }
            
            # Process based on intent
            response_data = await self._process_intent_rule_based(
                intent=intent,
                message=message,
                customer_id=customer_id,
                language=detected_lang,
                customer_memory=customer_memory,
                customer_preferences=customer_preferences
            )
            
            # Update memory
            self.memory_service.add_short_term_memory(
                customer_id=customer_id,
                message=message,
                response=response_data["response"],
                intent=intent.get('type', 'GENERAL'),
                confidence=intent.get('confidence', 0.0)
            )
            
            # Track session
            session_id = str(uuid.uuid4())
            self.active_sessions[customer_id] = self.active_sessions.get(customer_id, 0) + 1
            
            response_data.update({
                "session_id": session_id,
                "customer_id": customer_id,
                "language": detected_lang.value,
                "processing_method": "rule_based"
            })
            
            logger.info(f"✅ Rule-based processing completed successfully")
            return response_data
            
        except Exception as e:
            logger.error(f"❌ Error processing message: {e}")
            return {
                "response": self._get_error_response(Language.ENGLISH),
                "intent": {"type": "ERROR", "confidence": 1.0},
                "products": [],
                "suggestions": [],
                "session_id": str(uuid.uuid4()),
                "customer_id": customer_id,
                "language": "en",
                "processing_method": "error_fallback"
            }
    
    def _detect_language(self, message: str) -> Language:
        """Detect the language of the message"""
        # Simple language detection based on character patterns
        bengali_chars = sum(1 for c in message if '\u0980' <= c <= '\u09FF')
        total_chars = len(message.replace(' ', ''))
        
        if total_chars > 0:
            bengali_ratio = bengali_chars / total_chars
            if bengali_ratio > 0.3:
                return Language.BENGALI
            elif bengali_ratio > 0.1:
                return Language.MIXED
        
        return Language.ENGLISH
    
    def _get_error_response(self, language: Language) -> str:
        """Get error response in appropriate language"""
        if language == Language.BENGALI:
            return "দুঃখিত, আমি এখন কিছু সমস্যার মুখোমুখি। অনুগ্রহ করে আবার চেষ্টা করুন।"
        elif language == Language.MIXED:
            return "Sorry, আমি একটু সমস্যায় আছি। Please try again."
        else:
            return "Sorry, I'm experiencing some technical difficulties. Please try again."
    
    async def _process_intent_rule_based(self, intent: Dict, message: str, customer_id: str, 
                            language: Language, customer_memory: List, 
                            customer_preferences: Dict) -> Dict[str, Any]:
        """Process intent using rule-based approach"""
        
        intent_type = intent.get('type', 'GENERAL')
        confidence = intent.get('confidence', 0.5)
        
        if intent_type == 'GREETING':
            return await self._handle_greeting_rule_based(message, language, customer_preferences)
        
        elif intent_type == 'PRODUCT_RECOMMENDATION':
            return await self._handle_product_recommendation_rule_based(
                message, language, intent.get('entities', {}), customer_preferences
            )
        
        elif intent_type == 'FAQ':
            return await self._handle_faq_rule_based(message, language)
        
        elif intent_type == 'COMPLAINT':
            return await self._handle_complaint_rule_based(message, language, customer_id)
        
        else:
            return await self._handle_general_rule_based(message, language)
    
    async def _handle_greeting_rule_based(self, message: str, language: Language, 
                                    customer_preferences: Dict) -> Dict[str, Any]:
        """Handle greeting messages using rule-based approach"""
        
        greeting_responses = {
            Language.ENGLISH: "Hello! Welcome to Smart-Sells! 👋 How can I help you find the perfect product today?",
            Language.BENGALI: "হ্যালো! স্মার্ট-সেলসে আপনাকে স্বাগতম! 👋 আজ আমি কিভাবে আপনাকে সঠিক পণ্য খুঁজে পেতে সাহায্য করতে পারি?",
            Language.MIXED: "Hello! স্মার্ট-সেলসে স্বাগতম! 👋 How can I help you আজ?"
        }
        
        response = greeting_responses.get(language, greeting_responses[Language.ENGLISH])
        
        suggestions = ["Show me smartphones", "What's new?", "Best deals"]
        
        return {
            "response": response,
            "intent": {"type": "GREETING", "confidence": 0.95},
            "suggestions": suggestions,
            "products": []
        }
    
    async def _handle_product_recommendation_rule_based(self, message: str, language: Language,
                                                  entities: Dict, customer_preferences: Dict) -> Dict[str, Any]:
        """Handle product recommendation requests using rule-based approach"""
        
        # Extract search query
        search_query = message
        if entities.get('category'):
            search_query += f" {entities['category']}"
        
        # Search for products
        products = self.vector_service.search_products(search_query, limit=5)
        
        if not products:
            no_products_responses = {
                Language.ENGLISH: "Sorry, I couldn't find any products matching your criteria. Could you try a different search?",
                Language.BENGALI: "দুঃখিত, আপনার মানদণ্ড অনুযায়ী কোন পণ্য খুঁজে পাইনি। অন্য কিছু খোঁজার চেষ্টা করবেন?",
                Language.MIXED: "Sorry, আপনার criteria অনুযায়ী কোন product পাইনি। Try again?"
            }
            
            return {
                "response": no_products_responses.get(language, no_products_responses[Language.ENGLISH]),
                "intent": {"type": "PRODUCT_RECOMMENDATION", "confidence": 0.8},
                "suggestions": ["Try different keywords", "Browse categories", "Ask for help"],
                "products": []
            }
        
        # Generate response based on language
        if language == Language.BENGALI:
            response = f"আপনার জন্য {len(products)}টি দুর্দান্ত পণ্য খুঁজে পেয়েছি! 🛍️\n\n"
            for i, product in enumerate(products[:3], 1):
                response += f"{i}. {product['name']} - {product['price']} টাকা\n"
        elif language == Language.MIXED:
            response = f"আপনার জন্য {len(products)}টি great products পেয়েছি! 🛍️\n\n"
            for i, product in enumerate(products[:3], 1):
                response += f"{i}. {product['name']} - {product['price']} BDT\n"
        else:
            response = f"I found {len(products)} great products for you! 🛍️\n\n"
            for i, product in enumerate(products[:3], 1):
                response += f"{i}. {product['name']} - {product['price']} BDT\n"
        
        suggestions = ["Show more details", "Add to cart", "Compare prices"]
        
        return {
            "response": response,
            "intent": {"type": "PRODUCT_RECOMMENDATION", "confidence": 0.9},
            "suggestions": suggestions,
            "products": products[:3]
        }
    
    async def _handle_faq_rule_based(self, message: str, language: Language) -> Dict[str, Any]:
        """Handle FAQ questions using rule-based approach"""
        
        # Search FAQs
        faq_results = self.vector_service.search_faqs(message, limit=2)
        
        if not faq_results:
            no_faq_responses = {
                Language.ENGLISH: "I don't have specific information about that. Please contact our customer service for detailed help.",
                Language.BENGALI: "এই বিষয়ে আমার কাছে নির্দিষ্ট তথ্য নেই। বিস্তারিত সাহায্যের জন্য আমাদের কাস্টমার সার্ভিসে যোগাযোগ করুন।",
                Language.MIXED: "এই বিষয়ে specific information নেই। Customer service এ contact করুন।"
            }
            
            return {
                "response": no_faq_responses.get(language, no_faq_responses[Language.ENGLISH]),
                "intent": {"type": "FAQ", "confidence": 0.7},
                "suggestions": ["Contact support", "Ask another question"],
                "products": []
            }
        
        # Use the best matching FAQ
        best_faq = faq_results[0]
        response = best_faq['answer']
        
        suggestions = ["Ask another question", "Contact support", "Browse products"]
        
        return {
            "response": response,
            "intent": {"type": "FAQ", "confidence": 0.85},
            "suggestions": suggestions,
            "products": []
        }
    
    async def _handle_complaint_rule_based(self, message: str, language: Language, customer_id: str) -> Dict[str, Any]:
        """Handle complaints using rule-based approach"""
        complaint_responses = {
            Language.ENGLISH: "I'm sorry to hear about your concern. Let me connect you with our customer service team who can help resolve this issue.",
            Language.BENGALI: "আপনার সমস্যার কথা শুনে দুঃখিত। আমি আপনাকে আমাদের কাস্টমার সার্ভিস টিমের সাথে যোগাযোগ করিয়ে দিচ্ছি যারা এই সমস্যার সমাধান করতে পারবেন।",
            Language.MIXED: "আপনার problem এর জন্য sorry। Customer service team এর সাথে connect করাচ্ছি।"
        }
        
        response = complaint_responses.get(language, complaint_responses[Language.ENGLISH])
        
        # Mark as unanswered query for human follow-up
        self.memory_service.add_unanswered_query(customer_id, message, "COMPLAINT")
        
        return {
            "response": response,
            "intent": {"type": "COMPLAINT", "confidence": 0.9},
            "suggestions": ["Contact support immediately", "Speak to manager"],
            "products": []
        }
    
    async def _handle_general_rule_based(self, message: str, language: Language) -> Dict[str, Any]:
        """Handle general/unknown intents using rule-based approach"""
        
        general_responses = {
            Language.ENGLISH: "I understand you're looking for something. Could you please be more specific about what product or information you need?",
            Language.BENGALI: "আমি বুঝতে পারছি আপনি কিছু খুঁজছেন। আপনি কোন পণ্য বা তথ্য চান সে সম্পর্কে আরও নির্দিষ্ট করে বলতে পারেন?",
            Language.MIXED: "আমি understand করছি আপনি something খুঁজছেন। More specific করে বলতে পারেন?"
        }
        
        response = general_responses.get(language, general_responses[Language.ENGLISH])
        
        suggestions = ["Show me products", "Ask a question", "Get help"]
        
        return {
            "response": response,
            "intent": {"type": "GENERAL", "confidence": 0.6},
            "suggestions": suggestions,
            "products": []
        }
    
    async def extract_customer_info(self, conversation: str) -> Dict[str, Any]:
        """Extract customer info from conversation using LLM"""
        try:
            logger.info(f"🤖 Extracting customer info from conversation...")
            
            # Use LLM service to extract information
            extracted_data = self.llm_service.extract_customer_info(conversation)
            
            logger.info(f"✅ Customer info extracted successfully")
            
            return extracted_data
            
        except Exception as e:
            logger.error(f"❌ Error extracting customer info: {e}")
            return {}

    async def get_system_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        try:
            stats = self.memory_service.get_system_stats()
            
            return {
                "total_customers": len(self.active_sessions),
                "total_messages": stats.get("total_interactions", 0),
                "active_sessions": len([s for s in self.active_sessions.values() if s > 0]),
                "top_intents": stats.get("intent_breakdown", []),
                "unanswered_queries": stats.get("unanswered_count", 0),
                "processing_method": "langchain" if self.use_langchain else "rule_based",
                "langchain_available": self.use_langchain
            }
            
        except Exception as e:
            logger.error(f"Error getting system stats: {e}")
            return {
                "total_customers": 0,
                "total_messages": 0,
                "active_sessions": 0,
                "top_intents": [],
                "unanswered_queries": 0,
                "processing_method": "error",
                "langchain_available": False,
                "error": str(e)
            }
