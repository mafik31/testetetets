#!/bin/bash

# Lua Dumper Bot - Quick Start Script

echo "=================================="
echo "  Lua Dumper & Deobfuscator Bot"
echo "=================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed!"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✅ Python3 found: $(python3 --version)"
echo ""

# Check if requirements are installed
echo "Checking dependencies..."
if ! python3 -c "import discord" 2>/dev/null; then
    echo "📦 Installing requirements..."
    pip3 install -r requirements.txt
else
    echo "✅ Dependencies already installed"
fi

echo ""

# Check for bot token
if [ -z "$DISCORD_BOT_TOKEN" ]; then
    echo "⚠️  DISCORD_BOT_TOKEN environment variable not set"
    echo ""
    echo "You can:"
    echo "1. Set it now: export DISCORD_BOT_TOKEN='your-token'"
    echo "2. Enter it when the bot starts"
    echo "3. Create a .env file (copy from .env.example)"
    echo ""
fi

echo "🚀 Starting bot..."
echo ""

# Run the bot
python3 lua_dumper_bot.py