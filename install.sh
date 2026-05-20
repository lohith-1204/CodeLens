#!/bin/bash
# CodeLens – one-command setup

set -e

VENV_DIR=".venv"

echo "🔍 CodeLens Setup"
echo "=================="

# 1. Virtual environment
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv $VENV_DIR
fi

source $VENV_DIR/bin/activate

echo "⬇️  Installing dependencies..."
pip install -r requirements.txt -q

# 2. .env file
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo ""
    echo "⚠️  Created .env from template."
    echo "   Edit .env and add your GROQ_API_KEY before continuing."
    echo "   Get a free key at: https://console.groq.com"
    echo ""
else
    echo "✅ .env already exists."
fi

# 3. Install CLI
echo "🔧 Installing codelens CLI..."
pip install -e . -q

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Add your GROQ_API_KEY to .env"
echo "  2. codelens init --path <your-project>"
echo "  3. codelens ask \"How does this project work?\""
echo "  4. codelens chat  (interactive AI mode)"
echo "  5. uvicorn api:app --port 8000  (REST API)"
