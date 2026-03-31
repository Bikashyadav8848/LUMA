#!/usr/bin/env bash
# ─────────────────────────────────────────────────
#   LUMA Launch Script — Local Universal Agent
# ─────────────────────────────────────────────────
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo ""
echo "╔══════════════════════════════════════════════════╗"
echo "║         L U M A  Startup Checks                 ║"
echo "╚══════════════════════════════════════════════════╝"

# 1. Check Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "  → Starting Ollama server..."
    ollama serve &> /tmp/ollama_server.log &
    sleep 3
else
    echo "  ✓ Ollama is running."
fi

# 2. Check required models
for model in moondream llama3.2:1b; do
    if ollama list | grep -q "$model"; then
        echo "  ✓ Model '$model' found."
    else
        echo "  → Pulling model '$model'..."
        ollama pull "$model"
    fi
done

# 3. Check display is available
if [ -z "$DISPLAY" ]; then
    export DISPLAY=:0
fi
echo "  ✓ Display: $DISPLAY"

echo ""
echo "  🚀 Launching LUMA..."
echo ""

python3 luma.py
