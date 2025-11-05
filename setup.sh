#!/bin/bash
# Quick setup script for Raspberry Pi

echo "🎄 Christmas Light Music Sync - Setup Script"
echo "=============================================="
echo ""

# Check if running on Raspberry Pi
if [ ! -f /proc/device-tree/model ] || ! grep -q "Raspberry Pi" /proc/device-tree/model; then
    echo "⚠️  This doesn't appear to be a Raspberry Pi"
    echo "   Continuing anyway for development setup..."
    echo ""
fi

# Update system
echo "📦 Updating system packages..."
sudo apt update

# Install system dependencies
echo "📦 Installing system dependencies..."
sudo apt install -y python3-pip python3-dev git portaudio19-dev

# Install Python packages
echo "🐍 Installing Python packages..."
pip3 install -r requirements.txt

# Install LED library if on Raspberry Pi
if grep -q "Raspberry Pi" /proc/device-tree/model 2>/dev/null; then
    echo "💡 Installing LED controller library..."
    sudo pip3 install rpi_ws281x
else
    echo "⚠️  Skipping LED library (not on Raspberry Pi)"
fi

# Check if PulseAudio is installed for audio capture
if ! command -v pactl &> /dev/null; then
    echo "🔊 Installing PulseAudio for audio capture..."
    sudo apt install -y pulseaudio pavucontrol
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit config.yaml to match your setup"
echo "2. Connect your LED hardware"
echo "3. Run: python3 main.py"
echo ""
echo "For audio capture from Spotify/system audio:"
echo "  pactl load-module module-loopback latency_msec=1"
echo ""
echo "To list audio devices:"
echo "  python3 -c \"from src.audio_engine import AudioEngine; a = AudioEngine(); a.list_devices()\""
echo ""
