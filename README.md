## Hackathon Project: AI-Powered Shopping Automation

### Project Summary
Automate the regular shopping process using an AI-powered conversational agent. Customers interact via chat (simulated API for now), and the agent guides them through product search, selection, and order placement.

### Core Features
1. **Conversational Interface**
	- Simulate chat input via API (can be replaced with WhatsApp/Messenger webhook later).
	- Natural language understanding for customer queries.

2. **Product Search & Recommendation**
	- Search products by name, category, or description.
	- Recommend products based on user preferences or previous interactions.

3. **Product Selection**
	- Add/remove products to a virtual cart.
	- View cart summary.

4. **Product Details**
	- Display product images and prices for richer interaction.

5. **Order Placement**
	- Collect customer details (name, address, contact).
	- Confirm order and provide summary.

6. **Order Confirmation**
	- Simulate order placement (store in-memory or simple DB).
	- Send confirmation message.

### Suggested Enhancements
- Integrate payment simulation (mock, not real).
- Add order history for returning customers.
- Use LangChain tools for search, retrieval, and structured output.
- Modularize code for easy extension (e.g., plug in real webhooks later).

### Tech Stack
- **Python** (main language)
- **LangChain** (for LLM integration and conversational flows)
- **FastAPI** (for simulating chat API endpoints)
- **In-memory data structures** (for products, cart, orders; can use SQLite if time permits)
- **Optional**: Simple front-end (Streamlit or basic HTML) for demo

### Hackathon Strategy
- Focus on end-to-end flow: chat → search → select → order → confirm.
- Use mock data for products and customers (include images and prices).
- Prioritize conversational UX and automation logic.
- Leave integration points for future webhook/chat platform support.

### GitHub Copilot Instruction
Use GitHub Copilot to:
- Generate boilerplate code for FastAPI endpoints and LangChain agents.
- Suggest data models for products (with images and prices), cart, and orders.
- Help with conversational flow logic and error handling.
- Provide code completion and refactoring suggestions throughout the hackathon.
# ...existing code...
