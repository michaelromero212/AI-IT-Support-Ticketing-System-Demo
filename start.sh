#!/bin/bash

# Quick Start Script for AI IT Support Ticketing System
# This script helps set up and run the project

echo "🎫 AI IT Support Ticketing System - Quick Start"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10+ first."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

echo ""
echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo ""
echo "📥 Installing dependencies..."
echo "   (This may take 5-10 minutes on first run)"
pip install --upgrade pip -q
pip install -r requirements.txt -q

echo ""
echo "✅ Installation complete!"
echo ""
echo "================================================"
echo "Choose an option:"
echo "================================================"
echo ""
echo "1. 🌐 Start Streamlit Web Interface (Recommended)"
echo "2. 💻 Test CLI with example ticket"
echo "3. 🧪 Run installation test"
echo "4. 📊 View ticket statistics"
echo "5. ❌ Exit"
echo ""
read -p "Enter your choice (1-5): " choice

case $choice in
    1)
        echo ""
        echo "🚀 Starting Streamlit web interface..."
        echo "   The app will open in your browser at http://localhost:8501"
        echo ""
        streamlit run ui/app.py
        ;;
    2)
        echo ""
        echo "📝 Submitting example ticket via CLI..."
        echo ""
        python src/main.py submit --ticket "I cannot access my email. The login page keeps timing out."
        ;;
    3)
        echo ""
        echo "🧪 Running installation test..."
        echo ""
        python test_setup.py
        ;;
    4)
        echo ""
        echo "📊 Fetching ticket statistics..."
        echo ""
        python src/main.py stats
        ;;
    5)
        echo ""
        echo "👋 Goodbye!"
        exit 0
        ;;
    *)
        echo ""
        echo "❌ Invalid choice. Please run the script again."
        exit 1
        ;;
esac
