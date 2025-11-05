# Windows PC Setup Guide

Test the Christmas Light system on your Windows PC before buying hardware!

## Quick Setup (5 minutes)

### Step 1: Install Python

Check if you have Python 3.8+:
```bash
python --version
```

If not, download from: https://www.python.org/downloads/
- **Important:** Check "Add Python to PATH" during installation

### Step 2: Install Dependencies

Open PowerShell or Command Prompt in this folder:

```bash
# Install Python packages
pip install numpy scipy pyaudio pyyaml

# Note: rpi_ws281x will fail on Windows - that's fine!
# The code automatically uses simulation mode on Windows
```

### Step 3: Configure for Testing

Edit `config.yaml` and make sure you have reasonable LED counts (even though they're simulated):

```yaml
leds:
  brightness: 128

zones:
  - name: "Test Zone 1"
    start_led: 0
    end_led: 50
    default_pattern: "wave"
    color_scheme: ["#FF0000", "#00FF00", "#FFFFFF"]
```

### Step 4: Test Audio Capture

```bash
python test_audio.py
```

This will:
- List your audio devices
- Let you choose one (or use default)
- Show beat detection in real-time
- Display energy levels

**Play some music and watch it detect beats!** 🎵

### Step 5: Run the Main Program

```bash
python main.py
```

The program will:
- ⚠️ Warn you it's in simulation mode (expected on Windows)
- Capture audio and detect beats
- Update patterns (you won't see LEDs, but you'll see the beat indicators)
- Show FPS and energy levels

## Audio Capture Options on Windows

### Option A: Microphone (Easiest)
- Just have music playing near your mic
- Works immediately, no setup

### Option B: Stereo Mix (Better - Capture System Audio)

This lets you capture audio directly from Spotify/YouTube/etc.

**Enable Stereo Mix:**
1. Right-click speaker icon in taskbar
2. Select "Sounds"
3. Go to "Recording" tab
4. Right-click and check "Show Disabled Devices"
5. Right-click "Stereo Mix" → Enable
6. Set as default device

Then run:
```bash
python test_audio.py
```

And select the Stereo Mix device when prompted.

### Option C: Virtual Audio Cable (Professional)

Install VB-Audio Virtual Cable (free):
- Download: https://vb-audio.com/Cable/
- Route audio through it
- Best quality, no background noise

## Troubleshooting

### "No module named 'pyaudio'"

PyAudio can be tricky on Windows. Try:

```bash
# Option 1: Use pip
pip install pyaudio

# Option 2: If that fails, use prebuilt wheel
pip install pipwin
pipwin install pyaudio

# Option 3: Download .whl file manually
# From: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Then: pip install PyAudio‑0.2.11‑cp39‑cp39‑win_amd64.whl
```

### "Permission denied" errors

Run PowerShell/CMD as Administrator

### No audio detected

- Check Windows sound settings
- Make sure correct device is selected
- Try running `python test_audio.py` to list devices
- Test with different device numbers

## What You Can Test on Windows

✅ **Working:**
- Audio capture from mic/system
- Beat detection algorithm
- Pattern logic and timing
- Configuration changes
- Sensitivity tuning
- FPS and performance

❌ **Not Working (need Raspberry Pi):**
- Actual LED control
- GPIO interfacing
- WS2812B hardware communication

## Simulating LEDs Visually (Optional)

Want to SEE the patterns? I can add a simple matplotlib visualization:

```python
# Add to main.py to see patterns graphically
import matplotlib.pyplot as plt

def visualize_leds(buffer):
    plt.imshow([buffer], aspect='auto')
    plt.pause(0.01)
```

Let me know if you want this!

## When Ready to Buy Hardware

Once you're happy with the beat detection and configuration:

1. **Minimum Test Hardware (~$100):**
   - Raspberry Pi Zero 2 W ($15) or Pi 4 2GB ($45)
   - 5m WS2812B LED strip ($18)
   - 5V 10A power supply ($15)
   - Logic level shifter ($2)
   - Breadboard + wires ($10)

2. **Order from:**
   - Amazon (2-day shipping)
   - Adafruit (high quality)
   - Micro Center (if near you)

3. **Setup on Pi:**
   - Copy your working `config.yaml` to Pi
   - Run `./setup.sh` on Pi
   - Connect LEDs
   - Run same `main.py` - it auto-detects Pi hardware!

## Next Steps

1. ✅ Run `python test_audio.py` - verify audio works
2. ✅ Play music and watch beat detection
3. ✅ Tune sensitivity in config.yaml
4. ✅ Run `python main.py` to test full system
5. ✅ When satisfied, order Pi + LED hardware
6. ✅ Transfer config to Pi and connect real LEDs!

---

**You can literally test the core functionality RIGHT NOW with zero hardware cost!**
