from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

class MessageSource(str, Enum):
    FACEBOOK_MESSENGER = "facebook_messenger"
    WHATSAPP = "whatsapp"
    API_SIMULATION = "api_simulation"

class IntentType(str, Enum):
    PRODUCT_RECOMMENDATION = "product_recommendation"
    PRICE_INQUIRY = "price_inquiry"
    PRODUCT_INFO = "product_info"
    FAQ = "faq"
    GREETING = "greeting"
    ORDER_STATUS = "order_status"
    COMPLAINT = "complaint"
    UNKNOWN = "unknown"

class IntentMode(str, Enum):
    AUTO = "auto"  # Auto-reply if confidence > threshold
    SUGGESTION = "suggestion"  # Generate reply but wait for seller approval
    NO_ACTION = "no_action"  # Stop after intent identification

class Language(str, Enum):
    ENGLISH = "en"
    BENGALI = "bn"
    BANGLISH = "banglish"
    MIXED = "mixed"
    AUTO = "auto"

class ProductImage(BaseModel):
    """Product image with metadata"""
    id: str
    url: str
    alt_text: Optional[str] = None
    is_primary: bool = False
    order: int = 0  # Display order
    image_type: str = "product"  # product, lifestyle, detail, etc.

class Product(BaseModel):
    id: str
    name: str
    description: str
    price: float
    category: str
    images: List[ProductImage] = []  # Multiple images support
    stock: int = 0
    tags: List[str] = []
    embedding: Optional[List[float]] = None
    variants: Dict[str, Any] = {}  # Color, size variants
    
    @property
    def primary_image(self) -> Optional[ProductImage]:
        """Get the primary product image"""
        for img in self.images:
            if img.is_primary:
                return img
        return self.images[0] if self.images else None
    
    @property
    def image_urls(self) -> List[str]:
        """Get all image URLs"""
        return [img.url for img in self.images]

class Customer(BaseModel):
    id: str
    name: Optional[str] = None
    phone: Optional[str] = None
    messenger_id: Optional[str] = None
    preferences: Dict[str, Any] = {}
    language: Language = Language.ENGLISH
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(BaseModel):
    id: str
    customer_id: str
    message: str
    source: MessageSource
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    language: Optional[Language] = None
    is_sensitive: bool = False
    masked_message: Optional[str] = None

class Intent(BaseModel):
    type: IntentType
    confidence: float
    entities: Dict[str, Any] = {}
    mode: IntentMode = IntentMode.SUGGESTION
    threshold: float = 0.8

class AIResponse(BaseModel):
    message: str
    intent: Intent
    confidence: float
    requires_approval: bool = True
    suggested_actions: List[str] = []
    products: List[Product] = []

class UnansweredQuery(BaseModel):
    id: str
    customer_id: str
    query: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    is_resolved: bool = False
    resolution_method: Optional[str] = None

class Memory(BaseModel):
    customer_id: str
    short_term: List[Dict[str, Any]] = []
    long_term: Dict[str, Any] = {}
    last_updated: datetime = Field(default_factory=datetime.utcnow)
