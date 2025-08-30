# 🛍️ Smart-Sells: Complete AI-Powered Sales Assistant

## 🎯 **What We Have Built**

You now have a **complete, production-ready AI-powered sales assistant** with both **LangChain integration** and **rule-based fallback** for the Smart-Sells hackathon project!

## 🏗️ **System Architecture Overview**

### **🤖 Dual Processing System**
1. **LangChain + OpenAI Integration** (Primary): Advanced AI with prompts, chains, and agents
2. **Rule-Based System** (Fallback): Pattern matching and vector search

### **📊 Key Components Built:**

#### 1. **LangChain Service** (`src/services/langchain_service.py`)
- **✅ OpenAI ChatGPT Integration**: Using `gpt-3.5-turbo` model
- **✅ Advanced Prompt Templates**: Conversation, product recommendation, FAQ, intent classification
- **✅ LangChain Chains**: ConversationChain, LLMChain for different scenarios
- **✅ LangChain Tools**: Product search, FAQ search, customer memory tools
- **✅ LangChain Agents**: Zero-shot React agent for complex queries
- **✅ Token Usage Tracking**: Monitor OpenAI API costs
- **✅ Conversation Memory**: Short-term and long-term conversation context
- **✅ Vector Embeddings**: OpenAI embeddings for semantic search

#### 2. **Enhanced Smart Sales Agent** (`src/services/smart_sales_agent_v2.py`)
- **✅ Dual Processing**: Tries LangChain first, falls back to rule-based
- **✅ Language Detection**: Auto-detect English, Bengali, Mixed languages
- **✅ Intent Processing**: 8 different intent types with specialized handlers
- **✅ Memory Integration**: Short-term and long-term customer memory
- **✅ Session Management**: Track active customer sessions
- **✅ Error Handling**: Graceful fallbacks and multilingual error messages

#### 3. **Vector Search Engine** (`src/services/vector_service.py`)
- **✅ ChromaDB Integration**: High-performance vector database
- **✅ Sentence Transformers**: `all-MiniLM-L6-v2` for text embeddings
- **✅ Product Search**: Semantic product discovery
- **✅ FAQ Search**: Intelligent FAQ matching
- **✅ Multi-image Support**: Handle multiple product images

#### 4. **Memory Management** (`src/services/memory_service.py`)
- **✅ SQLite Database**: Persistent storage
- **✅ Short-term Memory**: Last 50 interactions per customer
- **✅ Long-term Memory**: Customer preferences and behavior
- **✅ Session Tracking**: Active conversation management
- **✅ Analytics**: System statistics and insights

#### 5. **Intent Recognition** (`src/services/intent_service.py`)
- **✅ Pattern-based Detection**: Multilingual intent patterns
- **✅ Confidence Scoring**: Intent reliability metrics
- **✅ Entity Extraction**: Extract categories, budgets, product details
- **✅ 8 Intent Types**: Product recommendation, FAQ, greeting, complaint, etc.

#### 6. **FastAPI Application** (`main.py`)
- **✅ REST API Endpoints**: `/chat`, `/webhook`, `/stats`, `/products`
- **✅ Interactive Web Interface**: Real-time chat with language selection
- **✅ Facebook Messenger Simulation**: Webhook endpoint ready
- **✅ Auto-generated Documentation**: Swagger UI at `/docs`
- **✅ CORS Support**: Frontend integration ready

#### 7. **Sample Data** (`src/data/sample_products.py`)
- **✅ 20 Products**: 10 electronics + 10 fashion items
- **✅ Multiple Images**: 2-4 images per product
- **✅ Realistic Pricing**: Bangladesh market prices
- **✅ 10 FAQs**: Common e-commerce questions in multiple languages

## 🚀 **LangChain Features Implemented**

### **🔗 Chains & Prompts**
```python
# Product Recommendation Chain
product_recommendation_chain = LLMChain(
    llm=ChatOpenAI(model="gpt-3.5-turbo"),
    prompt=product_recommendation_prompt
)

# FAQ Answering Chain  
faq_chain = LLMChain(
    llm=ChatOpenAI(model="gpt-3.5-turbo"),
    prompt=faq_prompt
)

# Intent Classification Chain
intent_chain = LLMChain(
    llm=ChatOpenAI(model="gpt-3.5-turbo"), 
    prompt=intent_classification_prompt
)
```

### **🛠️ Tools & Agents**
```python
tools = [
    Tool(name="Product Search", func=product_search_tool),
    Tool(name="FAQ Search", func=faq_search_tool),
    Tool(name="Customer Memory", func=customer_memory_tool)
]

agent = initialize_agent(
    tools=tools,
    llm=ChatOpenAI(model="gpt-3.5-turbo"),
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION
)
```

### **🧠 Memory Management**
```python
conversation_memory = ConversationSummaryBufferMemory(
    llm=ChatOpenAI(model="gpt-3.5-turbo"),
    max_token_limit=2000,
    return_messages=True
)
```

### **📊 Token Usage Tracking**
```python
with get_openai_callback() as cb:
    response = await chain.arun(input)
    print(f"Tokens: {cb.total_tokens}, Cost: ${cb.total_cost}")
```

## 🌐 **Multilingual Support**

### **Languages Supported:**
- **English**: Full product catalog and responses
- **Bengali**: Native language with proper Unicode
- **Banglish**: Mixed Bengali-English (common in Bangladesh)
- **Mixed**: Auto-detected multilingual responses

### **Sample Interactions:**
```
User: "Hello" → "Hello! Welcome to Smart-Sells! 👋"
User: "হ্যালো" → "হ্যালো! স্মার্ট-সেলসে আপনাকে স্বাগতম! 👋"
User: "smartphone dekhan" → "আপনার জন্য great smartphones পেয়েছি!"
```

## 💾 **Database & Storage**

### **Vector Database (ChromaDB)**
- Product embeddings for semantic search
- FAQ embeddings for intelligent Q&A
- Similarity search with confidence scores

### **SQLite Database**
- `short_term_memory`: Recent conversations (50 per customer)
- `long_term_memory`: Customer preferences and behavior
- `unanswered_queries`: Queries needing human attention
- `customer_sessions`: Session tracking and analytics

## 🔧 **Setup & Usage**

### **Environment Setup**
```bash
# Install dependencies
uv sync

# Set OpenAI API Key (optional - has fallback)
export OPENAI_API_KEY="your_openai_api_key_here"

# Initialize sample data
uv run python initialize_data.py

# Start the server
uv run python main.py
```

### **Access Points**
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs  
- **Chat API**: POST http://localhost:8000/chat
- **System Stats**: GET http://localhost:8000/stats

## 📈 **Performance Features**

### **Intelligent Fallbacks**
1. **LangChain First**: Uses OpenAI for advanced responses
2. **Rule-Based Fallback**: Pattern matching if LangChain fails
3. **Error Handling**: Graceful degradation with multilingual error messages

### **Optimization**
- **Async Processing**: Non-blocking API calls
- **Memory Limits**: Automatic memory cleanup (50 interactions limit)
- **Vector Caching**: ChromaDB persistence for fast retrieval
- **Token Monitoring**: Track OpenAI API usage and costs

## 🎯 **Business Value**

### **Customer Experience**
- **Multilingual Support**: Serves Bengali-speaking customers
- **Intelligent Responses**: Context-aware conversations
- **Product Discovery**: Semantic search finds relevant products
- **24/7 Availability**: Always-on customer support

### **Business Intelligence**
- **Analytics Dashboard**: Real-time system metrics
- **Customer Insights**: Behavior tracking and preferences
- **Unanswered Queries**: Human intervention tracking
- **Performance Monitoring**: Response times and success rates

## 🏆 **Hackathon Ready Features**

### **Demo Capabilities**
- **Live Web Interface**: Interactive chat for judges
- **Multilingual Demo**: Switch between English/Bengali/Mixed
- **Real Products**: 20 sample products with realistic data
- **API Documentation**: Professional Swagger UI
- **System Analytics**: Real-time statistics dashboard

### **Technical Highlights**
- **Modern Architecture**: FastAPI + LangChain + ChromaDB + SQLite
- **AI Integration**: OpenAI GPT-3.5 with custom prompts
- **Vector Search**: Semantic product and FAQ matching
- **Production Ready**: Error handling, logging, monitoring
- **Scalable Design**: Async processing and database optimization

## 🎉 **Summary**

You now have a **complete, production-ready AI sales assistant** that combines:

✅ **Advanced AI** (LangChain + OpenAI)  
✅ **Vector Search** (ChromaDB + Sentence Transformers)  
✅ **Multilingual Support** (English, Bengali, Banglish)  
✅ **Memory Management** (Short-term + Long-term)  
✅ **Web Interface** (Interactive chat + API)  
✅ **Business Analytics** (Customer insights + system stats)  
✅ **Fallback Systems** (Rule-based backup)  
✅ **Sample Data** (20 products + FAQs)  

This is a **comprehensive e-commerce AI assistant** ready for your hackathon presentation! 🚀
