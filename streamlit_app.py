"""
🛍️ Smart-Sells: Streamlit Chat Interface
AI-Powered Sales Assistant with Real-time Chat
"""
import streamlit as st
import asyncio
import os
import sys
import time
import json
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from typing import Dict, List, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.services.smart_sales_agent import SmartSalesAgent

# Page configuration
st.set_page_config(
    page_title="Smart-Sells AI Assistant",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    background: linear-gradient(90deg, #1f4e79 0%, #2e86de 100%);
    color: white;
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    margin-bottom: 20px;
}

.chat-message {
    padding: 10px 15px;
    margin: 10px 0;
    border-radius: 20px;
    max-width: 80%;
}

.user-message {
    background-color: #007bff;
    color: white;
    margin-left: auto;
    text-align: right;
}

.bot-message {
    background-color: #f1f3f4;
    color: #333;
    margin-right: auto;
}

.stAlert {
    margin-top: 10px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    text-align: center;
}

.suggestion-button {
    margin: 5px;
    padding: 8px 15px;
    background-color: #e3f2fd;
    border: 1px solid #2196f3;
    border-radius: 20px;
    color: #1976d2;
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)

# Initialize Smart Sales Agent
@st.cache_resource
def initialize_agent():
    """Initialize the Smart Sales Agent (cached)"""
    try:
        with st.spinner("🤖 Initializing Smart-Sells AI..."):
            agent = SmartSalesAgent()
        st.success("✅ Smart-Sells AI initialized successfully!")
        return agent
    except Exception as e:
        st.error(f"❌ Failed to initialize AI: {e}")
        return None

# Initialize session state
def initialize_session_state():
    """Initialize Streamlit session state"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "customer_id" not in st.session_state:
        st.session_state.customer_id = f"streamlit_user_{int(time.time())}"
    
    if "conversation_stats" not in st.session_state:
        st.session_state.conversation_stats = {
            "total_messages": 0,
            "intents": {},
            "languages": {},
            "response_times": []
        }
    
    if "system_stats" not in st.session_state:
        st.session_state.system_stats = {}

# Process message with the AI agent
async def process_message_async(agent, message, language):
    """Process message asynchronously"""
    response = await agent.process_message(
        customer_id=st.session_state.customer_id,
        message=message,
        language=language
    )
    return response

def process_message(agent, message, language):
    """Wrapper for async message processing"""
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        response = loop.run_until_complete(process_message_async(agent, message, language))
        loop.close()
        return response
    except Exception as e:
        st.error(f"Error processing message: {e}")
        return None

# Update conversation statistics
def update_stats(response_data, response_time):
    """Update conversation statistics"""
    stats = st.session_state.conversation_stats
    
    stats["total_messages"] += 1
    stats["response_times"].append(response_time)
    
    # Track intents
    intent_type = response_data.get("intent", {}).get("type", "unknown")
    stats["intents"][intent_type] = stats["intents"].get(intent_type, 0) + 1
    
    # Track languages
    language = response_data.get("language", "unknown")
    stats["languages"][language] = stats["languages"].get(language, 0) + 1

# Display product cards
def display_products(products):
    """Display product cards in an attractive format"""
    if not products:
        return
    
    st.markdown("### 🛍️ **Recommended Products**")
    
    cols = st.columns(min(len(products), 5))
    
    for i, product in enumerate(products[:5]):
        with cols[i]:
            st.markdown(f"""
            <div style="border: 1px solid #ddd; border-radius: 10px; padding: 15px; margin: 5px; background: white;">
                <h4 style="color: #1976d2; margin: 0 0 10px 0;">{product['name']}</h4>
                <p style="color: #666; font-size: 14px; margin: 5px 0;">{product.get('description', '')[:100]}...</p>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 10px;">
                    <span style="font-size: 18px; font-weight: bold; color: #d32f2f;">৳{product['price']}</span>
                    <span style="background: #e3f2fd; color: #1976d2; padding: 2px 8px; border-radius: 12px; font-size: 12px;">{product.get('category', '')}</span>
                </div>
                <div style="margin-top: 8px;">
                    <small style="color: #666;">Similarity: {product.get('similarity_score', 0):.1%}</small>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    product_options = {f"{p['name']} (৳{p['price']})": p['id'] for p in products}
    selected_products = st.multiselect(
        "Select products to order:",
        options=list(product_options.keys()),
        key="selected_products_multiselect"
    )
    
    if selected_products:
        st.session_state.order_flow["selected_products"] = [product_options[p] for p in selected_products]

# Display suggestions as clickable buttons
def display_suggestions(suggestions):
    """Display suggestion buttons"""
    if not suggestions:
        return
    
    st.markdown("### 💡 **Quick Actions**")
    
    cols = st.columns(min(len(suggestions), 3))
    
    # Create unique timestamp-based key with additional uniqueness factors
    timestamp = int(time.time() * 1000000)  # microseconds for better uniqueness
    session_id = id(st.session_state)  # unique session identifier
    
    for i, suggestion in enumerate(suggestions):
        with cols[i]:
            # Create a highly unique key using multiple factors
            unique_key = f"suggest_{i}_{timestamp}_{session_id}_{len(suggestion)}_{abs(hash(suggestion)) % 100000}"
            if st.button(suggestion, key=unique_key):
                return suggestion
    
    return None

# Sidebar with system information
def create_sidebar(agent):
    """Create sidebar with system information and controls"""
    with st.sidebar:
        st.markdown("""
        <div class="main-header">
            <h2>🛍️ Smart-Sells</h2>
            <p>AI-Powered Sales Assistant</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Language Selection
        st.markdown("### 🌍 **Language Settings**")
        language = st.selectbox(
            "Choose Language",
            options=["auto", "en", "bn", "mix"],
            format_func=lambda x: {
                "auto": "🔄 Auto Detect",
                "en": "🇺🇸 English", 
                "bn": "🇧🇩 বাংলা",
                "mix": "🌐 Mixed"
            }.get(x, x),
            key="language_selector"
        )
        
        # # System Status
        # st.markdown("### 📊 **System Status**")
        
        # if agent:
        #     langchain_status = "🟢 Available" if agent.use_langchain else "🟡 Rule-based"
        #     st.markdown(f"**AI Engine:** {langchain_status}")
        #     st.markdown(f"**Customer ID:** `{st.session_state.customer_id[:12]}...`")
        
        # # Conversation Statistics
        # st.markdown("### 📈 **Conversation Stats**")
        # stats = st.session_state.conversation_stats
        
        # st.metric("Total Messages", stats["total_messages"])
        
        # if stats["response_times"]:
        #     avg_time = sum(stats["response_times"]) / len(stats["response_times"])
        #     st.metric("Avg Response Time", f"{avg_time:.2f}s")
        
        # # Intent breakdown
        # if stats["intents"]:
        #     st.markdown("**Top Intents:**")
        #     for intent, count in sorted(stats["intents"].items(), key=lambda x: x[1], reverse=True)[:3]:
        #         st.markdown(f"- {intent}: {count}")
        
        # # Quick Actions
        # st.markdown("### ⚡ **Quick Actions**")
        
        # if st.button("🔄 Reset Conversation"):
        #     st.session_state.messages = []
        #     st.session_state.conversation_stats = {
        #         "total_messages": 0,
        #         "intents": {},
        #         "languages": {},
        #         "response_times": []
        #     }
        #     st.rerun()
        
        # if st.button("📊 Refresh Stats"):
        #     # Get fresh system stats
        #     try:
        #         loop = asyncio.new_event_loop()
        #         asyncio.set_event_loop(loop)
        #         fresh_stats = loop.run_until_complete(agent.get_system_stats())
        #         st.session_state.system_stats = fresh_stats
        #         loop.close()
        #         st.success("Stats refreshed!")
        #     except Exception as e:
        #         st.error(f"Error refreshing stats: {e}")
        
        # Sample messages
        st.markdown("### 💬 **Try These**")
        sample_messages = [
            "Hello! 👋",
            "হ্যালো! 👋",
            "Show me smartphones",
            "স্মার্টফোন দেখান",
            "What's your return policy?",
            "Delivery time koto din?"
        ]
        
        for msg in sample_messages:
            if st.button(msg, key=f"sample_{msg}", help="Click to send this message"):
                return msg, language
        
        return None, language

# Main chat interface
def main():
    """Main Streamlit application"""
    # Initialize session state
    initialize_session_state()
    
    # Initialize agent
    agent = initialize_agent()
    
    # Create sidebar and get controls
    sidebar_result = create_sidebar(agent)
    selected_message, language = sidebar_result if sidebar_result else (None, "auto")
    
    # Main content area
    st.markdown("""
    <div class="main-header">
        <h1>🛍️ Smart-Sells AI Assistant</h1>
        <p>Your intelligent shopping companion for Bangladesh's best products</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display system information
    if agent and st.session_state.system_stats:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🛍️ Products", st.session_state.system_stats.get("total_customers", 0))
        with col2:
            st.metric("💬 Messages", st.session_state.system_stats.get("total_messages", 0))
        with col3:
            st.metric("👥 Sessions", st.session_state.system_stats.get("active_sessions", 0))
        with col4:
            st.metric("❓ Pending", st.session_state.system_stats.get("unanswered_queries", 0))
    
    # Chat container
    chat_container = st.container()
    
    # Display conversation history
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if "products" in message and message["products"]:
                    display_products(message["products"])
                if "suggestions" in message and message["suggestions"]:
                    if suggestion := display_suggestions(message["suggestions"]):
                        selected_message = suggestion

    # Message input
    message_input = st.chat_input("Type your message here... আপনার বার্তা এখানে লিখুন...")
    user_message = selected_message or message_input

    # Conversational order flow state
    if "order_flow" not in st.session_state:
        st.session_state.order_flow = {
            "active": False,
            "selected_products": [],
            "customer_info": {},
            "order_created": False,
            "order_number": None
        }

    # Detect order intent (simple example: user says 'order' or 'buy')
    if user_message and agent:
        from src.services.order_service import OrderService
        order_service = OrderService()
        if any(word in user_message.lower() for word in ["order", "buy", "place order", "checkout"]):
            # Start order flow
            st.session_state.order_flow["active"] = True
            st.session_state.messages.append({"role": "user", "content": user_message})
            st.session_state.messages.append({"role": "assistant", "content": "Great! Please tell me your name, mobile number, and address to place your order."})
            st.rerun()
            return

        # If order flow is active, extract info using LLM
        if st.session_state.order_flow["active"] and not st.session_state.order_flow["order_created"]:
            # Add user message to chat
            st.session_state.messages.append({"role": "user", "content": user_message})
            
            # Use LLM to extract info
            conversation = "\n".join([m["content"] for m in st.session_state.messages])
            extracted_info = asyncio.run(agent.extract_customer_info(conversation))
            
            # Update customer info
            if extracted_info:
                import json
                extracted_info = json.loads(json.dumps(extracted_info))
                st.session_state.order_flow["customer_info"].update(**extracted_info)

            info = st.session_state.order_flow["customer_info"]
            
            # If all info present, create order
            if all(k in info and info[k] for k in ["name", "mobile", "address"]):
                # Get selected products from session (simulate for now)
                selected_products = st.session_state.get("selected_products_multiselect", [], key="multi-select-2")
                # If not found, fallback to order_flow
                if not selected_products:
                    selected_products = st.session_state.order_flow.get("selected_products", [])
                # Create order in DB
                order_number = order_service.create_order(
                    customer_name=info["name"],
                    customer_mobile=info["mobile"],
                    customer_address=info["address"],
                    product_ids=selected_products
                )
                st.session_state.order_flow["order_created"] = True
                st.session_state.order_flow["order_number"] = order_number
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"✅ Order placed successfully!\nOrder Number: {order_number}\nName: {info['name']}\nMobile: {info['mobile']}\nAddress: {info['address']}"
                })
                st.rerun()
                return
            else:
                # Ask for missing info
                missing = [k for k in ["name", "mobile", "address"] if k not in info or not info[k]]
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Please provide your {', '.join(missing)}."
                })
                st.rerun()
                return
        
        # Normal message processing
        if not st.session_state.order_flow["active"]:
            st.session_state.messages.append({"role": "user", "content": user_message})
            start_time = time.time()
            with st.spinner("🤖 AI is thinking..."):
                response_data = process_message(agent, user_message, language)
            response_time = time.time() - start_time
            if response_data:
                ai_response = {
                    "role": "assistant",
                    "content": response_data["response"],
                    "products": response_data.get("products", []),
                    "suggestions": response_data.get("suggestions", []),
                    "intent": response_data.get("intent", {}),
                    "processing_method": response_data.get("processing_method", "unknown")
                }
                st.session_state.messages.append(ai_response)
                update_stats(response_data, response_time)
                with st.expander("🔍 Response Details"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.json({
                            "Intent": response_data.get("intent", {}),
                            "Language": response_data.get("language", "unknown"),
                            "Processing Method": response_data.get("processing_method", "unknown")
                        })
                    with col2:
                        st.json({
                            "Response Time": f"{response_time:.2f}s",
                            "Products Found": len(response_data.get("products", [])),
                            "Suggestions": len(response_data.get("suggestions", []))
                        })
                    if "token_usage" in response_data and response_data["token_usage"]:
                        st.json({"Token Usage": response_data["token_usage"]})
                st.rerun()

    if not agent:
        st.error("❌ AI Assistant is not available. Please check the logs.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; margin-top: 20px;">
        <p>🛍️ <strong>Smart-Sells AI Assistant</strong></p>
        <p><em>Supports English, Bengali, and Banglish languages</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    # Set OpenAI API key if available
    if not os.getenv("OPENAI_API_KEY"):
        st.warning("⚠️ OpenAI API key not set. Using rule-based processing.")
    
    main()
