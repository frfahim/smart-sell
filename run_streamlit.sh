#!/bin/bash

# 🛍️ Smart-Sells Streamlit Launcher
echo "🚀 Starting Smart-Sells AI Assistant..."
echo "================================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run 'uv sync' first."
    exit 1
fi

# Initialize data if needed
echo "📊 Initializing sample data..."
uv run python initialize_data.py

# Start Streamlit app
echo "🎯 Launching Streamlit interface..."
echo "📱 The app will open in your browser automatically"
echo "🌐 URL: http://localhost:8501"
echo "================================================"

uv run streamlit run streamlit_app.py --server.port 8501 --server.headless false
