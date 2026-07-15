#!/bin/bash

# Quick start script for Constraint-Based Problem Solver (Linux/Mac)
# Make it executable: chmod +x run.sh
# Run it: ./run.sh

echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║   Constraint-Based Problem Solver - Quick Start        ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 not found! Please install Python 3.8+"
    exit 1
fi

echo "✓ Python found: $(python3 --version)"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "✗ Failed to create virtual environment"
        exit 1
    fi
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "🔄 Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "✗ Failed to activate virtual environment"
    exit 1
fi
echo "✓ Virtual environment activated"

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "✗ Failed to install dependencies"
    exit 1
fi
echo "✓ Dependencies installed"

# Check Ollama status
echo ""
echo "🔍 Checking Ollama status..."
sleep 2

# Start the application
echo ""
echo "🚀 Starting Constraint-Based Problem Solver..."
echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║   Application will open in your browser shortly        ║"
echo "║   URL: http://localhost:5000                           ║"
echo "║                                                        ║"
echo "║   Make sure Ollama is running:                        ║"
echo "║   Run 'ollama serve' in another terminal              ║"
echo "║                                                        ║"
echo "║   Press Ctrl+C to stop the server                     ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Try to open browser (macOS/Linux)
sleep 2
if command -v open &> /dev/null; then
    # macOS
    open http://localhost:5000
elif command -v xdg-open &> /dev/null; then
    # Linux
    xdg-open http://localhost:5000 &
fi

# Run Flask app
python app.py
