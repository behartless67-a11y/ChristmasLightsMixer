# Quick Start Guide

Get your Christmas lights syncing to music in 30 minutes!

## 🎯 Overview

This system uses:
- **Raspberry Pi** to analyze audio and generate patterns
- **WS2812B LED strips** that you can individually control
- **Python** to tie it all together with beat detection and effects

## 📦 What You Need

### Minimum Test Setup
- Raspberry Pi (any model with GPIO)
- WS2812B LED strip (even 1 meter/30 LEDs is enough to test!)
- 5V power supply for LEDs
- Logic level shifter (3.3V → 5V)
- A few wires

**Budget: ~$100-150**

## 🚀 Three-Step Setup

### Step 1: Hardware (15 min)

```
[Raspberry Pi GPIO 18] → [Level Shifter] → [LED Data Wire]
[Pi GND] → [Level Shifter GND] → [LED GND]
[5V Power Supply] → [LED 5V + GND]
```

**Important:** Connect all grounds together!

See [HARDWARE_GUIDE.md](HARDWARE_GUIDE.md) for detailed wiring.

### Step 2: Software (10 min)

```bash
# On your Raspberry Pi:

# 1. Clone this repo
git clone <your-repo>
cd ChristmasHolidayMusicLights

# 2. Run setup script
chmod +x setup.sh
./setup.sh

# 3. Edit configuration
nano config.yaml
# Change num_leds to match your setup
```

### Step 3: Test & Run (5 min)

```bash
# Test LEDs first
python3 test_leds.py

# Test audio
python3 test_audio.py

# Run the main program!
sudo python3 main.py
```

## 🎵 Audio Input Options

### Option A: Microphone (Easiest)
Just plug in a USB mic and go! Play music near the microphone.

### Option B: Spotify/System Audio (Better)
Capture audio directly from your music player:

```bash
# Install PulseAudio
sudo apt install pulseaudio

# Enable audio loopback
pactl load-module module-loopback latency_msec=1

# Now audio from Spotify will be captured!
```

### Option C: Bluetooth Speaker (Advanced)
Connect to a Bluetooth speaker and capture the audio before it goes out.

## 🎨 Patterns

Built-in patterns:
- **wave**: Smooth wave motion
- **pulse**: Pulses on beats
- **sparkle**: Random twinkles
- **rainbow**: Color cycle

Edit in [config.yaml](config.yaml):

```yaml
zones:
  - name: "Window"
    start_led: 0
    end_led: 50
    default_pattern: "wave"  # ← Change this!
    color_scheme: ["#FF0000", "#00FF00", "#FFFFFF"]
```

## 🎛️ Tuning

### Too sensitive / Not sensitive enough?

Edit `config.yaml`:

```yaml
beat_detection:
  sensitivity: 1.0  # Try 0.5 (less) or 2.0 (more)
```

### Lights lagging behind music?

```yaml
audio:
  buffer_size: 1024  # Smaller = less lag, but less stable
```

### Want brighter/dimmer?

```yaml
leds:
  brightness: 128  # 0 (off) to 255 (max)
```

## 🐛 Common Issues

### "No audio detected"
- Check microphone is plugged in
- Run `python3 test_audio.py` to test
- Try different audio device in config

### "LEDs not lighting up"
- Run `sudo python3 main.py` (needs sudo for GPIO)
- Check wiring (especially grounds!)
- Try `python3 test_leds.py` first

### "Permission denied" for GPIO
```bash
sudo python3 main.py
```

### "Wrong colors"
- WS2812B uses GRB order (this is handled automatically)
- If still wrong, might be voltage drop - add power injection

## 📈 Scaling Up

Once you have the basics working:

1. **Add more LEDs**: Just update `config.yaml` with new LED count
2. **Add zones**: Copy zone config for each area (window, garage, etc.)
3. **Try different patterns**: Change `default_pattern` per zone
4. **Adjust colors**: Edit `color_scheme` with your favorite colors

For 400+ feet, see [HARDWARE_GUIDE.md](HARDWARE_GUIDE.md) for ESP32 setup.

## 🎄 Example Setups

### Bedroom Test (1 meter strip)
```yaml
zones:
  - name: "Test Strip"
    start_led: 0
    end_led: 30
    default_pattern: "rainbow"
    color_scheme: ["#FF0000", "#00FF00", "#0000FF"]
```

### Window + Door (2 zones)
```yaml
zones:
  - name: "Window"
    start_led: 0
    end_led: 60
    default_pattern: "wave"
    color_scheme: ["#FF0000", "#FFFFFF"]

  - name: "Door"
    start_led: 60
    end_led: 120
    default_pattern: "pulse"
    color_scheme: ["#00FF00", "#FFD700"]
```

### Full House (3 zones)
```yaml
zones:
  - name: "Windows"
    start_led: 0
    end_led: 100
    default_pattern: "wave"
    color_scheme: ["#FF0000", "#00FF00", "#FFFFFF"]

  - name: "Garage"
    start_led: 100
    end_led: 200
    default_pattern: "pulse"
    color_scheme: ["#0000FF", "#FFFFFF"]

  - name: "Trees"
    start_led: 200
    end_led: 300
    default_pattern: "sparkle"
    color_scheme: ["#FF0000", "#00FF00", "#FFD700", "#FFFFFF"]
```

## 💡 Pro Tips

1. **Start small**: Test with 1-2 meters before buying 400 feet!
2. **Label zones**: Put tape on LED strips with zone names
3. **Test indoors first**: Easier to debug before mounting outside
4. **Power injection**: Every 5 meters for long runs
5. **Use IP65+ LEDs** for outdoor installations
6. **Keep data wires short**: <1 meter from Pi to first LED

## 🆘 Need Help?

1. Read [README.md](README.md) for full documentation
2. Check [HARDWARE_GUIDE.md](HARDWARE_GUIDE.md) for wiring help
3. Run test scripts to isolate issues
4. Open a GitHub issue with details

## 🎉 Next Steps

Once working:
- Experiment with different patterns per zone
- Adjust sensitivity for your music style
- Try different color schemes
- Add more zones
- Build weatherproof enclosures for outdoor use

**Have fun and happy holidays! 🎄**
