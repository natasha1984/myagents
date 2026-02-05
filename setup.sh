#!/bin/bash

# Setup script for Multi-Agent Chat Server

echo "🚀 Setting up Multi-Agent Chat Server..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file and add your API credentials"
else
    echo "✅ .env file already exists"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit the .env file and add your API credentials:"
echo "   - For GitHub Models: Add your GitHub token"
echo "   - For OpenAI: Add your OpenAI API key"
echo ""
echo "2. Start the server:"
echo "   source venv/bin/activate  # Activate virtual environment"
echo "   python server.py          # Start the server"
echo ""
echo "3. Open http://localhost:5000 in your browser"
echo ""
