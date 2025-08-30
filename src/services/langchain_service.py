"""
LangChain Service for Smart-Sells
Integrates OpenAI LLM with LangChain for advanced prompt management and chains
"""
import os
import logging
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain.chains import ConversationChain, LLMChain
from langchain.memory import ConversationBufferMemory, ConversationSummaryBufferMemory
from langchain.schema import BaseMessage, HumanMessage, AIMessage, SystemMessage
from langchain.tools import Tool
from langchain.agents import AgentType, initialize_agent
from langchain.callbacks import get_openai_callback

from src.models.schemas import Product, Intent, IntentType, Language
from src.services.vector_service import VectorService
from src.services.memory_service import MemoryService

logger = logging.getLogger(__name__)

class LangChainService:
    """Enhanced LangChain service with OpenAI integration"""
    
    def __init__(self):
        """Initialize LangChain components"""
        try:
            # Initialize OpenAI API key
            self.openai_api_key = os.getenv("OPENAI_API_KEY")
            if not self.openai_api_key:
                logger.warning("OPENAI_API_KEY not found in environment. Using placeholder.")
                self.openai_api_key = "sk-placeholder-key"
            
            # Initialize LLM
            self.llm = ChatOpenAI(
                api_key=self.openai_api_key,
                model="gpt-3.5-turbo",
                temperature=0.7,
                max_tokens=500
            )
            
            # Initialize embeddings
            self.embeddings = OpenAIEmbeddings(
                api_key=self.openai_api_key,
                model="text-embedding-ada-002"
            )
            
            # Initialize services
            self.vector_service = VectorService()
            self.memory_service = MemoryService()
            
            # Initialize conversation memory
            self.conversation_memory = ConversationSummaryBufferMemory(
                llm=self.llm,
                max_token_limit=2000,
                memory_key="history",
                input_key="input"
            )
            
            # Initialize prompt templates
            self._setup_prompt_templates()
            
            # Initialize chains
            self._setup_chains()
            
            # Initialize tools and agent
            self._setup_tools_and_agent()
            
            logger.info("LangChain service initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing LangChain service: {e}")
            raise
    
    def _setup_prompt_templates(self):
        """Setup various prompt templates for different scenarios"""
        
        # Main conversation prompt (compatible with ConversationChain)
        self.conversation_prompt = PromptTemplate(
            input_variables=["history", "input"],
            template="""You are a helpful AI sales assistant for an e-commerce platform in Bangladesh. 
Your name is Smart-Sells Assistant. You can communicate in English, Bengali, and Banglish (mixed Bengali-English).

Your capabilities:
- Product recommendations based on customer preferences
- Answer questions about products, prices, delivery, etc.
- Help with order management and customer support
- Provide information about company policies

Guidelines:
- Be friendly, helpful, and professional
- Detect the customer's preferred language and respond accordingly
- If asked about products, recommend from our available inventory
- For complex queries, break them down and handle step by step
- Always try to be helpful and guide customers towards a purchase
- Use emojis sparingly and appropriately

Previous conversation:
{history}

Current message: {input}
Assistant: """
        )
        
        # Product recommendation prompt
        self.product_recommendation_prompt = PromptTemplate(
            input_variables=["customer_query", "products", "customer_preferences", "language"],
            template="""Based on the customer query and available products, provide personalized product recommendations.

Customer Query: {customer_query}
Customer Language: {language}
Customer Preferences: {customer_preferences}

Available Products:
{products}

Instructions:
1. Analyze the customer query to understand their needs
2. Match products based on relevance, price range, and preferences
3. Provide 2-3 top recommendations with brief explanations
4. Respond in the customer's preferred language ({language})
5. Include product name, price, and key features
6. Be persuasive but honest about product benefits

Response:"""
        )
        
        # FAQ answering prompt
        self.faq_prompt = PromptTemplate(
            input_variables=["question", "faq_results", "language"],
            template="""Answer the customer's question using the provided FAQ information.

Customer Question: {question}
Language: {language}

Relevant FAQ Information:
{faq_results}

Instructions:
1. Provide a clear, helpful answer based on the FAQ information
2. Respond in the customer's preferred language ({language})
3. If the FAQ doesn't fully answer the question, provide what information you can
4. Be friendly and professional
5. Suggest contacting customer service if needed

Answer:"""
        )
        
        # Intent classification prompt
        self.intent_classification_prompt = PromptTemplate(
            input_variables=["message", "conversation_history"],
            template="""Classify the customer's intent from their message.

Customer Message: {message}
Recent Conversation: {conversation_history}

Intent Categories:
1. PRODUCT_RECOMMENDATION - Looking for product suggestions
2. PRICE_INQUIRY - Asking about product prices
3. PRODUCT_INFO - Requesting specific product details
4. FAQ - General questions about policies, delivery, etc.
5. GREETING - Hello, hi, or conversation starters
6. CART_MANAGEMENT - Adding/removing items from cart
7. ORDER_STATUS - Checking order status or history
8. COMPLAINT - Issues, problems, or complaints

Provide your classification as a JSON object:
{{"intent": "INTENT_NAME", "confidence": 0.95, "entities": {{"category": "electronics", "budget": "50000"}}}}

Classification:"""
        )
    
    def _setup_chains(self):
        """Setup LangChain chains for different operations"""
        
        # Main conversation chain
        self.conversation_chain = ConversationChain(
            llm=self.llm,
            memory=self.conversation_memory,
            prompt=self.conversation_prompt,
            verbose=True
        )
        
        # Product recommendation chain
        self.product_recommendation_chain = LLMChain(
            llm=self.llm,
            prompt=self.product_recommendation_prompt,
            verbose=True
        )
        
        # FAQ answering chain
        self.faq_chain = LLMChain(
            llm=self.llm,
            prompt=self.faq_prompt,
            verbose=True
        )
        
        # Intent classification chain
        self.intent_chain = LLMChain(
            llm=self.llm,
            prompt=self.intent_classification_prompt,
            verbose=True
        )
    
    def _setup_tools_and_agent(self):
        """Setup tools and agent for complex operations"""
        
        # Define tools
        self.tools = [
            Tool(
                name="Product Search",
                description="Search for products based on customer query. Use this when customer asks about specific products or categories.",
                func=self._product_search_tool
            ),
            Tool(
                name="FAQ Search",
                description="Search for frequently asked questions. Use this for policy, delivery, payment, or general business questions.",
                func=self._faq_search_tool
            ),
            Tool(
                name="Customer Memory",
                description="Get customer's previous interactions and preferences. Use this to personalize responses.",
                func=self._customer_memory_tool
            )
        ]
        
        # Initialize agent
        self.agent = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            max_iterations=3
        )
    
    def _product_search_tool(self, query: str) -> str:
        """Tool function for product search"""
        try:
            results = self.vector_service.search_products(query, limit=5)
            if not results:
                return "No products found for this query."
            
            product_info = []
            for result in results:
                product_info.append(
                    f"Product: {result['name']}\n"
                    f"Price: {result['price']} BDT\n"
                    f"Category: {result['category']}\n"
                    f"Description: {result['description'][:100]}...\n"
                    f"Similarity Score: {result['similarity_score']:.2f}\n"
                )
            
            return "\n".join(product_info)
            
        except Exception as e:
            logger.error(f"Error in product search tool: {e}")
            return "Error searching for products."
    
    def _faq_search_tool(self, query: str) -> str:
        """Tool function for FAQ search"""
        try:
            results = self.vector_service.search_faqs(query, limit=3)
            if not results:
                return "No FAQ information found for this query."
            
            faq_info = []
            for result in results:
                faq_info.append(
                    f"Q: {result['question']}\n"
                    f"A: {result['answer']}\n"
                    f"Relevance: {result['similarity_score']:.2f}\n"
                )
            
            return "\n".join(faq_info)
            
        except Exception as e:
            logger.error(f"Error in FAQ search tool: {e}")
            return "Error searching FAQ information."
    
    def _customer_memory_tool(self, customer_id: str) -> str:
        """Tool function for getting customer memory"""
        try:
            short_term = self.memory_service.get_short_term_memory(customer_id)
            long_term = self.memory_service.get_long_term_memory(customer_id)
            
            memory_info = []
            
            if long_term.get('preferences'):
                memory_info.append(f"Customer Preferences: {long_term['preferences']}")
            
            if short_term:
                recent_messages = [msg['message'] for msg in short_term[-3:]]
                memory_info.append(f"Recent Messages: {', '.join(recent_messages)}")
            
            return "\n".join(memory_info) if memory_info else "No previous customer information found."
            
        except Exception as e:
            logger.error(f"Error in customer memory tool: {e}")
            return "Error retrieving customer information."
    
    async def process_message_with_langchain(self, 
                                           customer_id: str, 
                                           message: str, 
                                           language: Language = Language.AUTO) -> Dict[str, Any]:
        """Process message using LangChain with full AI capabilities"""
        try:
            with get_openai_callback() as cb:
                # Step 1: Classify intent using LangChain
                conversation_history = self._get_conversation_context(customer_id)
                
                # Step 1: Classify intent using LLM
                intent_result = await self._classify_intent_with_llm(message, conversation_history)
                
                # Store current intent for memory service
                self._current_intent = intent_result.get('intent', 'general_conversation')
                
                # Step 2: Get customer context
                customer_context = self._get_customer_context(customer_id)
                
                # Step 3: Generate response based on intent
                if intent_result['intent'] == 'PRODUCT_RECOMMENDATION':
                    response = await self._handle_product_recommendation(
                        message, customer_context, language, intent_result.get('entities', {})
                    )
                elif intent_result['intent'] == 'FAQ':
                    response = await self._handle_faq_with_llm(message, language)
                elif intent_result['intent'] in ['GREETING', 'GENERAL']:
                    response = await self._handle_general_conversation(
                        message, customer_context, language
                    )
                else:
                    # Use agent for complex queries
                    response = await self._handle_with_agent(
                        message, customer_id, language
                    )
                
                # Step 4: Update memory
                self._update_conversation_memory(customer_id, message, response['text'])
                
                # Step 5: Log token usage
                logger.info(f"OpenAI API Usage - Tokens: {cb.total_tokens}, Cost: ${cb.total_cost:.4f}")
                
                return {
                    'response': response['text'],
                    'intent': intent_result,
                    'products': response.get('products', []),
                    'suggestions': response.get('suggestions', []),
                    'token_usage': {
                        'total_tokens': cb.total_tokens,
                        'prompt_tokens': cb.prompt_tokens,
                        'completion_tokens': cb.completion_tokens,
                        'total_cost': cb.total_cost
                    }
                }
                
        except Exception as e:
            logger.error(f"Error processing message with LangChain: {e}")
            return {
                'response': 'আমি দুঃখিত, এখন একটু সমস্যা হচ্ছে। অনুগ্রহ করে কিছুক্ষণ পর আবার চেষ্টা করুন। / Sorry, I am having some technical difficulties. Please try again later.',
                'intent': {'type': 'ERROR', 'confidence': 1.0},
                'products': [],
                'suggestions': [],
                'token_usage': {'total_tokens': 0, 'total_cost': 0.0}
            }
    
    async def _classify_intent_with_llm(self, message: str, conversation_history: str) -> Dict[str, Any]:
        """Classify intent using LLM"""
        try:
            result = await self.intent_chain.arun(
                message=message,
                conversation_history=conversation_history
            )
            
            # Parse JSON result
            import json
            intent_data = json.loads(result.strip())
            return intent_data
            
        except Exception as e:
            logger.error(f"Error classifying intent with LLM: {e}")
            # Fallback to rule-based intent classification
            return {'intent': 'GENERAL', 'confidence': 0.5, 'entities': {}}
    
    async def _handle_product_recommendation(self, 
                                           message: str, 
                                           customer_context: Dict, 
                                           language: Language,
                                           entities: Dict) -> Dict[str, Any]:
        """Handle product recommendation using LangChain"""
        try:
            # Search for products
            search_query = message
            if entities.get('category'):
                search_query += f" {entities['category']}"
            
            products = self.vector_service.search_products(search_query, limit=5)
            
            # Format products for prompt
            products_text = "\n".join([
                f"- {p['name']}: {p['price']} BDT - {p['description'][:100]}..."
                for p in products
            ])
            
            # Generate recommendation using LLM
            response = await self.product_recommendation_chain.arun(
                customer_query=message,
                products=products_text,
                customer_preferences=customer_context.get('preferences', 'No preferences available'),
                language=language.value
            )
            
            return {
                'text': response,
                'products': products[:3],  # Top 3 products
                'suggestions': ['Show more products', 'Add to cart', 'Ask for details']
            }
            
        except Exception as e:
            logger.error(f"Error handling product recommendation: {e}")
            return {
                'text': 'আমি পণ্যের সুপারিশ দিতে সমস্যায় পড়েছি। / I am having trouble providing product recommendations.',
                'products': [],
                'suggestions': []
            }
    
    async def _handle_faq_with_llm(self, message: str, language: Language) -> Dict[str, Any]:
        """Handle FAQ using LangChain"""
        try:
            # Search FAQs
            faq_results = self.vector_service.search_faqs(message, limit=3)
            
            # Format FAQ results
            faq_text = "\n".join([
                f"Q: {faq['question']}\nA: {faq['answer']}\n"
                for faq in faq_results
            ])
            
            # Generate answer using LLM
            response = await self.faq_chain.arun(
                question=message,
                faq_results=faq_text,
                language=language.value
            )
            
            return {
                'text': response,
                'suggestions': ['Contact customer service', 'Ask another question']
            }
            
        except Exception as e:
            logger.error(f"Error handling FAQ: {e}")
            return {
                'text': 'আমি এই প্রশ্নের উত্তর দিতে সমস্যায় পড়েছি। / I am having trouble answering this question.',
                'suggestions': []
            }
    
    async def _handle_general_conversation(self, 
                                         message: str, 
                                         customer_context: Dict, 
                                         language: Language) -> Dict[str, Any]:
        """Handle general conversation using ConversationChain"""
        try:
            # ConversationChain only needs the input message
            # The history is automatically managed by the conversation memory
            response = await self.conversation_chain.apredict(input=message)
            
            return {
                'text': response,
                'suggestions': ['Show me products', 'Ask a question', 'Get help']
            }
            
        except Exception as e:
            logger.error(f"Error handling general conversation: {e}")
            return {
                'text': 'হ্যালো! আমি কিভাবে আপনাকে সাহায্য করতে পারি? / Hello! How can I help you?',
                'suggestions': ['Show me products', 'Ask a question']
            }
    
    async def _handle_with_agent(self, message: str, customer_id: str, language: Language) -> Dict[str, Any]:
        """Handle complex queries using LangChain agent"""
        try:
            # Prepare agent input with customer context
            agent_input = f"Customer ID: {customer_id}\nMessage: {message}\nLanguage: {language.value}"
            
            response = await self.agent.arun(agent_input)
            
            return {
                'text': response,
                'suggestions': []
            }
            
        except Exception as e:
            logger.error(f"Error handling with agent: {e}")
            return {
                'text': 'আমি এই বিষয়ে আরো জানার চেষ্টা করছি। / I am trying to learn more about this.',
                'suggestions': []
            }
    
    def _get_conversation_context(self, customer_id: str) -> str:
        """Get recent conversation context"""
        try:
            memory = self.memory_service.get_short_term_memory(customer_id)
            if memory:
                recent_messages = memory[-3:]  # Last 3 messages
                context = ". ".join([msg['message'] for msg in recent_messages])
                return context
            return ""
        except Exception as e:
            logger.error(f"Error getting conversation context: {e}")
            return ""
    
    def _get_customer_context(self, customer_id: str) -> Dict[str, Any]:
        """Get customer context including preferences and history"""
        try:
            long_term = self.memory_service.get_long_term_memory(customer_id)
            short_term = self.memory_service.get_short_term_memory(customer_id)
            
            return {
                'preferences': long_term.get('preferences', ''),
                'recent_context': '. '.join([msg['message'] for msg in short_term[-2:]]) if short_term else '',
                'interaction_count': len(short_term) if short_term else 0
            }
        except Exception as e:
            logger.error(f"Error getting customer context: {e}")
            return {}
    
    def _update_conversation_memory(self, customer_id: str, human_message: str, ai_response: str):
        """Update conversation memory"""
        try:
            # Update LangChain memory
            self.conversation_memory.save_context(
                {"input": human_message},
                {"output": ai_response}
            )
            
            # Update our custom memory service
            intent_type = getattr(self, '_current_intent', 'general_conversation')
            self.memory_service.add_short_term_memory(
                customer_id=customer_id,
                message=human_message,
                response=ai_response,
                intent=intent_type,
                confidence=0.8
            )
            
        except Exception as e:
            logger.error(f"Error updating conversation memory: {e}")
    
    def get_conversation_summary(self, customer_id: str) -> str:
        """Get conversation summary using LangChain"""
        try:
            return self.conversation_memory.moving_summary_buffer
        except Exception as e:
            logger.error(f"Error getting conversation summary: {e}")
            return "No conversation summary available."
