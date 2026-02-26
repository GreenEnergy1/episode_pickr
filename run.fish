#!/usr/bin/env fish

# Create virtual environment if it doesn't exist
if not test -d venv
    python3 -m venv venv
end

# Activate virtual environment
source venv/bin/activate.fish

# Install dependencies
pip install -r requirements.txt

# Run the Flask application
python app.py
