# Smart-Sells: AI-Powered Shopping Automation

## Introduction
Smart-Sells is an AI-powered conversational assistant designed to automate and enhance the regular shopping experience. Customers interact with the system via chat, where the agent intelligently guides them through product discovery, selection, and order placement. The solution is built for modern sales teams and e-commerce businesses, supporting multilingual conversations and seamless integration with product and order management workflows.

## Tech Stack
- **Python**
- **LangChain** (LLM integration, conversational flows, semantic search)
- **OpenAI** (LLM and embeddings)
- **Streamlit** (interactive chat UI)
- **FastAPI** (API endpoints for chat simulation and backend services)
- **SQLite** (persistent storage for products, orders, and FAQs)
- **ChromaDB** (vector database for semantic product and FAQ search)

## Core Features
1. **Conversational Interface**
   - Real-time chat with natural language understanding
   - Multilingual support: English, Bengali, Banglish

2. **Product Search & Recommendation**
   - Semantic search by name, category, or description
   - Personalized recommendations based on user preferences and history

3. **Product Selection**
   - Add/remove products to a virtual cart
   - View cart summary and product details (images, prices)

4. **Order Placement**
   - Conversational collection of customer details (name, address, contact)
   - AI-guided checkout and confirmation

5. **Order Confirmation**
   - Simulate order placement and store in database
   - Provide order summary and confirmation message

6. **FAQ & Policy Handling**
   - Automated responses to common queries (delivery, payment, refund, etc.)
   - Vector search for business FAQs

7. **Seller Tools**
   - Track unanswered queries
   - Dynamic intent tuning and prompt updates

## Suggested Enhancements
- Integrate payment simulation (mock)
- Add order history for returning customers
- Modular code structure for easy extension (e.g., real webhooks, external APIs)

