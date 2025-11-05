# Christmas Light Music Sync

Real-time audio-reactive Christmas light controller that syncs LED patterns to music with beat detection and multiple zones.

## Features

- **Real-time Audio Analysis**: Beat detection and frequency analysis
- **Multiple Zones**: Control different areas independently (windows, garage, trees, etc.)
- **Dynamic Patterns**: Wave, pulse, sparkle, and rainbow effects
- **Audio Reactive**: Patterns respond to beats and energy levels
- **FM Radio Broadcasting**: Broadcast music to car radios! 📻 (Optional add-on)
- **Scalable**: Start with a small test setup, scale to 400+ feet
- **Web Interface Ready**: Architecture supports web control (coming soon)

## Hardware Requirements

### Budget Testing Setup (~$52-112)

**Minimum to get started (using existing Pi 3):**
- WS2812B LED Strip (5m/16ft, 150 LEDs) - $18-22
- 5V 10A Power Supply - $14
- Logic Level Shifter (3.3V to 5V) - $7
- Breadboard + Jumper Wires - $13

**LED System Total: ~$52-56**

**Optional FM Radio Add-On (+$60):**
- FM Transmitter (0.5W Fail-Safe) - $45
- Audio Splitter - $8
- RCA Cable - $7

**Complete System with FM Radio: ~$112-116** 📻

See [SHOPPING_CART.md](SHOPPING_CART.md) for direct buy links!

### Full Scale Setup (400ft)

For the complete 400ft installation:
- Raspberry Pi 4 (4GB or 8GB) - $55-75
- 3-4 ESP32 boards for distributed control - $30-40
- WS2812B LED Strips (122 meters) - $400-800
- Multiple 5V Power Supplies - $100-150
- Power injection cables and connectors - $50-100
- Weatherproof enclosures - $50

**Total: ~$685-1215**

## Wiring Diagram

```
Raspberry Pi              LED Strip
-----------              ----------
[GPIO 18] ----+
              |
              +---> [Level Shifter] ---> [Data In]

[5V]     -----------------> [5V+]
[GND]    -----------------> [GND]

Power Supply (5V 10A)
--------------------
[+5V] ---> LED Strip [5V+]
[GND] ---> LED Strip [GND] + Pi [GND]
```

**Important Notes:**
- Use a logic level shifter between Pi (3.3V) and LEDs (5V)
- Connect power supply ground to both Pi ground and LED ground
- For long strips (>5m), use power injection every 5 meters
- Keep data wire short (<1 meter from Pi to first LED)

## Software Installation

### 1. Set Up Raspberry Pi

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3-pip python3-dev git portaudio19-dev

# Clone this repository
git clone <your-repo-url>
cd ChristmasHolidayMusicLights

# Install Python packages
pip3 install -r requirements.txt

# Install LED library (on Raspberry Pi only)
sudo pip3 install rpi_ws281x
```

### 2. Configure Audio

#### Option A: Using System Audio (Spotify, etc.)

Install PulseAudio loopback to capture system audio:

```bash
# Install PulseAudio tools
sudo apt install -y pulseaudio pavucontrol

# Load loopback module
pactl load-module module-loopback latency_msec=1

# List audio devices to find the right one
python3 -c "from src.audio_engine import AudioEngine; a = AudioEngine(); a.list_devices()"
```

#### Option B: Using External Microphone

Just plug in a USB microphone and it should work with default settings.

### 3. Configure Your Setup

Edit [config.yaml](config.yaml):

```yaml
# Set your LED count and GPIO pin
leds:
  gpio_pin: 18        # GPIO pin (18, 10, or 21)
  brightness: 128     # 0-255

# Configure your zones
zones:
  - name: "Window Outline"
    start_led: 0
    end_led: 50       # Adjust to your LED count
    default_pattern: "wave"
    color_scheme: ["#FF0000", "#00FF00", "#FFFFFF"]

  # Add more zones as needed
```

### 4. Run the Program

```bash
# Standard run
python3 main.py

# Or with sudo if you get permission errors
sudo python3 main.py
```

## Configuration Guide

### Audio Settings

```yaml
audio:
  sample_rate: 44100      # Audio sample rate (44100 is standard)
  buffer_size: 2048       # Larger = more stable, smaller = more responsive
  device: null            # null = default, or device number
```

### Beat Detection

```yaml
beat_detection:
  sensitivity: 1.0        # 0.5 = less sensitive, 2.0 = more sensitive
  min_beat_interval: 0.1  # Minimum seconds between beats
```

### LED Settings

```yaml
leds:
  type: ws2812b           # LED type (ws2812b, ws2811, sk6812)
  gpio_pin: 18            # GPIO pin (use 18 for PWM)
  brightness: 128         # Global brightness (0-255)
```

### Zones

Each zone is a section of LEDs that can have its own pattern:

```yaml
zones:
  - name: "Zone Name"
    start_led: 0          # First LED index
    end_led: 50           # Last LED index (exclusive)
    default_pattern: "wave"  # Pattern name
    color_scheme:         # List of hex colors
      - "#FF0000"         # Red
      - "#00FF00"         # Green
      - "#FFFFFF"         # White
```

### Available Patterns

- **wave**: Smooth wave moving across the zone
- **pulse**: Pulsing effect on beats
- **sparkle**: Random sparkles
- **rainbow**: Rainbow cycle effect

## Testing Without Hardware

The program will automatically detect if you're not on a Raspberry Pi and run in simulation mode. You can test all the audio analysis and beat detection on your computer:

```bash
# Run on Windows/Mac/Linux - LED updates will be simulated
python main.py
```

## Troubleshooting

### "No audio input detected"

```bash
# List available audio devices
python3 -c "from src.audio_engine import AudioEngine; a = AudioEngine(); a.list_devices()"

# Set device in config.yaml
audio:
  device: 2  # Use the device number from the list
```

### "Permission denied" for GPIO

```bash
# Run with sudo
sudo python3 main.py

# Or add user to gpio group
sudo usermod -a -G gpio $USER
# Then logout and login again
```

### LEDs not lighting up

1. Check wiring (especially ground connections)
2. Verify GPIO pin number in config.yaml
3. Try a different GPIO pin (18, 10, or 21)
4. Check power supply is adequate
5. Test with a simple LED script first

### Audio lag

- Reduce `buffer_size` in config.yaml (try 1024)
- Use a USB audio interface instead of built-in audio
- Close other audio applications

## Scaling to 400 Feet

For large installations:

1. **Use ESP32 Controllers**: Deploy multiple ESP32 boards as LED controllers
   - Each ESP32 can handle ~1000 LEDs
   - Raspberry Pi sends pattern data via WiFi/MQTT
   - Reduces data cable length issues

2. **Power Injection**: Add power every 5 meters
   - Each LED draws ~60mA at full white
   - 150 LEDs = 9A at full brightness
   - Use multiple power supplies

3. **Network Distribution**:
   - Install WLED firmware on ESP32s
   - Use WLED's E1.31/DMX protocol
   - Sync multiple controllers

## Next Steps

- [ ] Add web interface for live control
- [ ] MQTT support for ESP32 controllers
- [ ] Frequency band visualization (bass, mids, treble)
- [ ] Save and load pattern sequences
- [ ] Spotify API integration for track info
- [ ] Machine learning beat detection
- [ ] Mobile app control

## License

MIT License - See LICENSE file

## Contributing

Pull requests welcome! Please open an issue first to discuss changes.

## Support

- Issues: [GitHub Issues](https://github.com/yourusername/ChristmasHolidayMusicLights/issues)
- Discussions: [GitHub Discussions](https://github.com/yourusername/ChristmasHolidayMusicLights/discussions)

---

Made with ❤️ for the holidays
