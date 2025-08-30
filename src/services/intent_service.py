import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import re
from typing import Dict, Any, List
from src.models.schemas import IntentType, Intent, Language, ChatMessage, IntentMode
import logging

logger = logging.getLogger(__name__)

class IntentService:
    def __init__(self):
        """Initialize intent service with pattern matching rules"""
        self.intent_patterns = {
            IntentType.GREETING: [
                r'\b(hello|hi|hey|good morning|good afternoon|good evening|assalamu alaikum|namaskar)\b',
                r'\b(কেমন আছেন|হ্যালো|হাই|নমস্কার|আস্সালামু আলাইকুম)\b',
                r'\b(start|begin|help me)\b'
            ],
            IntentType.PRODUCT_RECOMMENDATION: [
                r'\b(recommend|suggest|show me|looking for|need|want to buy|find|search)\b.*\b(product|item|gadget|phone|laptop|shoes|clothes)\b',
                r'\b(কি কিনবো|সাজেস্ট|রেকমেন্ড|দেখান|পণ্য|কিনতে চাই)\b',
                r'\b(best|top|popular|trending)\b.*\b(product|item|gadget|phone|laptop|shoes|clothes)\b'
            ],
            IntentType.PRICE_INQUIRY: [
                r'\b(price|cost|how much|rate|expensive|cheap|budget)\b',
                r'\b(দাম|কত টাকা|প্রাইস|খরচ|কস্ট)\b',
                r'\b(within|under|below)\b.*\b(taka|tk|bdt|\$)\b'
            ],
            IntentType.PRODUCT_INFO: [
                r'\b(details|specification|info|information|tell me about|describe|features)\b',
                r'\b(বিস্তারিত|তথ্য|স্পেসিফিকেশন|ফিচার)\b',
                r'\b(what is|how does|comparison|compare|review)\b'
            ],
            IntentType.FAQ: [
                r'\b(how to|can you|is it possible|help|support|policy|return|exchange|warranty|delivery|shipping)\b',
                r'\b(কিভাবে|সাহায্য|হেল্প|পলিসি|রিটার্ন|ডেলিভারি|শিপিং|ওয়ারেন্টি)\b',
                r'\b(cash on delivery|cod|payment|return policy|shipping time)\b'
            ],
            IntentType.ORDER_STATUS: [
                r'\b(order|track|status|delivery|shipped|tracking number)\b',
                r'\b(অর্ডার|ট্র্যাক|স্ট্যাটাস|ডেলিভারি|শিপ)\b',
                r'\b(where is my|order number|tracking)\b'
            ],
            IntentType.COMPLAINT: [
                r'\b(complain|complaint|problem|issue|defective|broken|wrong|damaged)\b',
                r'\b(সমস্যা|অভিযোগ|নষ্ট|ভাঙা|খারাপ)\b',
                r'\b(not working|poor quality|disappointed|unsatisfied)\b'
            ]
        }
        
        # Configuration for intent modes based on confidence
        self.intent_config = {
            IntentType.GREETING: {"mode": IntentMode.AUTO, "threshold": 0.8},
            IntentType.PRODUCT_RECOMMENDATION: {"mode": IntentMode.SUGGESTION, "threshold": 0.7},
            IntentType.PRICE_INQUIRY: {"mode": IntentMode.AUTO, "threshold": 0.8},
            IntentType.PRODUCT_INFO: {"mode": IntentMode.SUGGESTION, "threshold": 0.7},
            IntentType.FAQ: {"mode": IntentMode.AUTO, "threshold": 0.8},
            IntentType.ORDER_STATUS: {"mode": IntentMode.SUGGESTION, "threshold": 0.6},
            IntentType.COMPLAINT: {"mode": IntentMode.NO_ACTION, "threshold": 0.9},
            IntentType.UNKNOWN: {"mode": IntentMode.NO_ACTION, "threshold": 0.5}
        }
    
    def identify_intent(self, message: ChatMessage, context: str = "") -> Intent:
        """Identify intent using pattern matching and context"""
        message_text = message.message.lower().strip()
        
        # First try pattern matching for quick identification
        for intent_type, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, message_text, re.IGNORECASE | re.UNICODE):
                    entities = self._extract_entities(message.message, intent_type)
                    confidence = self._calculate_confidence(message_text, intent_type, entities)
                    
                    config = self.intent_config.get(intent_type, {"mode": IntentMode.SUGGESTION, "threshold": 0.7})
                    
                    return Intent(
                        type=intent_type,
                        confidence=confidence,
                        entities=entities,
                        mode=config["mode"],
                        threshold=config["threshold"]
                    )
        
        # Fallback: try to identify based on keywords and context
        fallback_intent = self._fallback_intent_identification(message_text, context)
        return fallback_intent
    
    def _calculate_confidence(self, message: str, intent_type: IntentType, entities: Dict[str, Any]) -> float:
        """Calculate confidence score based on various factors"""
        base_confidence = 0.7
        
        # Boost confidence based on specific keywords
        keyword_boosts = {
            IntentType.GREETING: ["hello", "hi", "start", "হ্যালো"],
            IntentType.PRODUCT_RECOMMENDATION: ["recommend", "suggest", "show", "need", "want", "সাজেস্ট"],
            IntentType.PRICE_INQUIRY: ["price", "cost", "দাম", "টাকা"],
            IntentType.PRODUCT_INFO: ["details", "info", "specification", "বিস্তারিত"],
            IntentType.FAQ: ["help", "how", "policy", "সাহায্য"],
            IntentType.ORDER_STATUS: ["order", "track", "delivery", "অর্ডার"],
            IntentType.COMPLAINT: ["problem", "issue", "complain", "সমস্যা"]
        }
        
        boosts = keyword_boosts.get(intent_type, [])
        for keyword in boosts:
            if keyword in message.lower():
                base_confidence += 0.1
        
        # Boost confidence if entities are found
        if entities:
            base_confidence += 0.05 * len(entities)
        
        # Cap confidence at 0.95
        return min(base_confidence, 0.95)
    
    def _extract_entities(self, message: str, intent_type: IntentType) -> Dict[str, Any]:
        """Extract entities based on intent type"""
        entities = {}
        message_lower = message.lower()
        
        if intent_type == IntentType.PRODUCT_RECOMMENDATION:
            # Extract product categories
            categories = {
                'smartphone': ['phone', 'mobile', 'smartphone', 'iphone', 'samsung', 'galaxy'],
                'laptop': ['laptop', 'computer', 'macbook', 'notebook'],
                'footwear': ['shoes', 'sneakers', 'boots', 'sandals'],
                'clothing': ['shirt', 'jeans', 'dress', 'jacket', 'panjabi', 'পাঞ্জাবি'],
                'audio': ['headphones', 'earphones', 'speaker', 'airpods'],
                'accessories': ['watch', 'sunglasses', 'bag', 'wallet']
            }
            
            for category, keywords in categories.items():
                if any(keyword in message_lower for keyword in keywords):
                    entities['category'] = category
                    break
            
            # Extract price range
            price_patterns = [
                r'under (\d+)',
                r'below (\d+)',
                r'within (\d+)',
                r'budget (\d+)',
                r'(\d+) taka',
                r'(\d+) tk'
            ]
            
            for pattern in price_patterns:
                match = re.search(pattern, message_lower)
                if match:
                    entities['budget'] = int(match.group(1))
                    break
        
        elif intent_type == IntentType.PRICE_INQUIRY:
            # Look for specific product mentions
            entities['product_mentioned'] = True
            
        elif intent_type == IntentType.PRODUCT_INFO:
            # Extract what kind of info is needed
            info_types = ['specification', 'features', 'review', 'comparison', 'warranty']
            for info_type in info_types:
                if info_type in message_lower:
                    entities['info_type'] = info_type
                    break
        
        elif intent_type == IntentType.ORDER_STATUS:
            # Extract order number if present
            order_pattern = r'order[#\s]*(\w+)'
            match = re.search(order_pattern, message_lower)
            if match:
                entities['order_number'] = match.group(1)
        
        return entities
    
    def _fallback_intent_identification(self, message: str, context: str) -> Intent:
        """Fallback intent identification using simple heuristics"""
        
        # Common greeting words across languages
        if any(word in message for word in ['hello', 'hi', 'start', 'begin', 'হ্যালো', 'হাই']):
            return Intent(
                type=IntentType.GREETING,
                confidence=0.6,
                entities={},
                mode=IntentMode.AUTO,
                threshold=0.8
            )
        
        # Product-related keywords
        product_keywords = ['product', 'item', 'buy', 'purchase', 'need', 'want', 'show', 'find']
        if any(word in message for word in product_keywords):
            return Intent(
                type=IntentType.PRODUCT_RECOMMENDATION,
                confidence=0.5,
                entities={},
                mode=IntentMode.SUGGESTION,
                threshold=0.7
            )
        
        # Price-related keywords
        price_keywords = ['price', 'cost', 'expensive', 'cheap', 'দাম', 'টাকা']
        if any(word in message for word in price_keywords):
            return Intent(
                type=IntentType.PRICE_INQUIRY,
                confidence=0.6,
                entities={},
                mode=IntentMode.AUTO,
                threshold=0.8
            )
        
        # Help/FAQ keywords
        help_keywords = ['help', 'how', 'can', 'support', 'policy', 'সাহায্য']
        if any(word in message for word in help_keywords):
            return Intent(
                type=IntentType.FAQ,
                confidence=0.5,
                entities={},
                mode=IntentMode.AUTO,
                threshold=0.8
            )
        
        # Default to unknown
        return Intent(
            type=IntentType.UNKNOWN,
            confidence=0.3,
            entities={},
            mode=IntentMode.NO_ACTION,
            threshold=0.5
        )
    
    def should_auto_reply(self, intent: Intent) -> bool:
        """Determine if the response should be sent automatically"""
        return (intent.mode == IntentMode.AUTO and 
                intent.confidence >= intent.threshold)
    
    def needs_human_approval(self, intent: Intent) -> bool:
        """Determine if human approval is needed before sending response"""
        return (intent.mode == IntentMode.SUGGESTION or 
                intent.confidence < intent.threshold or
                intent.type == IntentType.COMPLAINT)
