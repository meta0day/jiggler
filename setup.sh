#!/bin/bash
# Setup script for Mouse Jiggler (Mac/Linux)

echo "==================================="
echo "Mouse Jiggler Setup"
echo "==================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3 from https://www.python.org/downloads/"
    exit 1
fi

echo "Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "==================================="
echo "Setup Complete!"
echo "==================================="
echo ""
echo "To run the application:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the basic version:"
echo "   python mouse_jiggler.py"
echo ""
echo "3. Run the version with system tray support:"
echo "   python mouse_jiggler_tray.py"
echo ""
echo "To deactivate the virtual environment:"
echo "   deactivate"
echo ""
