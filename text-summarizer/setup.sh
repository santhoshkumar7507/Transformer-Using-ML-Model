#!/bin/bash
# Quick Start Script for Text Summarizer (Linux/Mac)

echo ""
echo "============================================================"
echo "         AI Text Summarizer - Quick Start Setup"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

echo "[✓] Python detected"
python3 --version
echo ""

# Create virtual environment
echo "[*] Creating virtual environment..."
python3 -m venv venv

echo "[✓] Virtual environment created"
echo ""

# Activate virtual environment
echo "[*] Activating virtual environment..."
source venv/bin/activate

echo "[✓] Virtual environment activated"
echo ""

# Install requirements
echo "[*] Installing required packages..."
echo "This may take 5-10 minutes on first run..."
echo ""

pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install packages"
    exit 1
fi

echo ""
echo "[✓] All packages installed successfully!"
echo ""
echo "============================================================"
echo "              Setup Complete!"
echo "============================================================"
echo ""
echo "To run the Text Summarizer, execute:"
echo "     python summarizer.py"
echo ""
echo "The virtual environment will stay activated."
echo ""
