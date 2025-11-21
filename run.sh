#!/bin/bash
# Run Mouse Jiggler - Advanced Edition (Mac/Linux)

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Run the advanced version with all features
python mouse_jiggler_advanced.py
