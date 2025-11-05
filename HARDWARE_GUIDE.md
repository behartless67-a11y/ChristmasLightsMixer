# Hardware Setup Guide

Complete guide for setting up your Christmas light hardware.

## Shopping List with Links

### Testing Setup (~$100)

| Item | Quantity | Approx Price | Notes |
|------|----------|--------------|-------|
| Raspberry Pi Zero 2 W | 1 | $15 | Budget option |
| OR Raspberry Pi 4 (2GB) | 1 | $45 | Better performance |
| MicroSD Card (32GB) | 1 | $8 | Class 10 or better |
| USB-C Power Supply | 1 | $8 | 5V 3A for Pi 4 |
| WS2812B Strip (5m, 30 LED/m) | 1 | $18 | 150 LEDs total |
| 5V 10A Power Supply | 1 | $15 | For LEDs |
| Logic Level Shifter | 1 | $2 | 3.3V to 5V |
| Breadboard | 1 | $5 | For prototyping |
| Jumper Wires | 1 pack | $5 | Male-to-female |

**Total: ~$103-133**

### Full Scale Setup (400ft)

| Item | Quantity | Approx Price | Notes |
|------|----------|--------------|-------|
| Raspberry Pi 4 (4GB) | 1 | $65 | Central controller |
| ESP32 Dev Boards | 4 | $40 | Zone controllers |
| WS2812B Strip (5m, 60 LED/m) | 24 rolls | $600 | 7,200 LEDs total |
| 5V 60A Power Supply | 3 | $150 | Meanwell LRS-350-5 |
| Power injection cables | - | $50 | 18AWG wire |
| Weatherproof boxes | 4 | $40 | For controllers |
| Connectors & misc | - | $50 | JST connectors, etc |

**Total: ~$995**

## LED Strip Specifications

### WS2812B (Recommended)
- **Voltage**: 5V DC
- **Current**: ~60mA per LED at full white
- **Protocol**: Single wire data
- **Speed**: 800kHz
- **Weatherproof**: IP65 (water resistant) or IP67 (waterproof)
- **Density**: 30, 60, or 144 LEDs/meter

### Other Compatible LEDs
- **WS2811**: Similar to WS2812B, external driver IC
- **SK6812**: RGBW variant with white channel
- **APA102**: Dual wire (clock + data), better for long runs

## Power Requirements

### Calculating Power Needs

Each LED draws approximately:
- **Maximum (full white)**: 60mA @ 5V = 0.3W
- **Average (patterns)**: 20mA @ 5V = 0.1W
- **Minimum (single color)**: 20mA @ 5V = 0.1W

For 150 LEDs (test setup):
- Maximum: 150 × 60mA = 9A
- Average: 150 × 20mA = 3A
- **Recommended PSU**: 10A (with headroom)

For 7,200 LEDs (full setup):
- Maximum: 7200 × 60mA = 432A (!!)
- Average: 7200 × 20mA = 144A
- **Recommended PSU**: 3× 60A = 180A (with headroom)

### Power Injection

**Why?** Voltage drop causes LEDs to dim and change color over distance.

**Rule of thumb**: Inject power every 5 meters (150-300 LEDs)

**How to wire:**
```
[PSU +5V] ----+---> LED Strip 0m
              |
              +---> LED Strip 5m
              |
              +---> LED Strip 10m
              |
[PSU GND] ----+---> All GND connections
```

## Wiring Diagrams

### Basic Setup (Single Strip)

```
Raspberry Pi 4                    WS2812B LED Strip
--------------                    -----------------

[3.3V] ----------+
                 |
[GPIO 18] -------+---> [Logic Level Shifter]
                       [LV] [HV]
                       [3.3V][5V]
                         |    |
                         |    +---------> [Data In]
                         |
[GND] -------------------+--------+-----> [GND]
                                  |
                                  |
5V Power Supply                   |
---------------                   |
[+5V] ----------------------------+-----> [+5V]
[GND] --------------------------------------> [GND]
```

### Multi-Zone Setup (with ESP32s)

```
[Raspberry Pi] (WiFi/Ethernet)
      |
      | (MQTT/OSC/E1.31)
      |
      +---> [ESP32 #1] ---> Zone 1 LEDs (Window)
      |
      +---> [ESP32 #2] ---> Zone 2 LEDs (Garage)
      |
      +---> [ESP32 #3] ---> Zone 3 LEDs (Trees)
      |
      +---> [ESP32 #4] ---> Zone 4 LEDs (Yard)

Each ESP32:
[GPIO 16] ---> [Level Shifter] ---> [LED Data In]
[5V/GND]  ---> [LED 5V/GND]
```

## Assembly Instructions

### Step 1: Prepare the Raspberry Pi

1. Flash Raspberry Pi OS Lite to SD card (use Raspberry Pi Imager)
2. Enable SSH before first boot (create empty file named `ssh` in boot partition)
3. Boot Pi and connect via SSH
4. Run setup commands from main README

### Step 2: Wire the Logic Level Shifter

The level shifter converts 3.3V signals from Pi to 5V for LEDs.

```
Level Shifter Connections:
- LV (Low Voltage Side): 3.3V from Pi
- HV (High Voltage Side): 5V from LED power supply
- LV1: GPIO 18 from Pi
- HV1: Data line to LED strip
- GND: Common ground for everything
```

**Critical**: All grounds must be connected together (Pi, LEDs, Power Supply)

### Step 3: Connect LED Strip

1. Cut LED strip to desired length (only cut at marked points)
2. Note the direction - look for arrows indicating data flow
3. Connect to level shifter output:
   - Red wire = 5V+
   - White/Green wire = Data
   - Black wire = GND

### Step 4: Connect Power Supply

⚠️ **DANGER: Mains voltage** - If using AC-DC power supply, have an electrician help!

1. Connect LED power supply to mains (if AC-DC)
2. Connect power supply +5V and GND to LED strip +5V and GND
3. Connect power supply GND to Raspberry Pi GND
4. **Do NOT connect power supply +5V to Pi** - Pi has its own power

### Step 5: Test

Before running the main program, test with a simple script:

```python
# test_leds.py
from rpi_ws281x import PixelStrip, Color
import time

LED_COUNT = 150
LED_PIN = 18
LED_BRIGHTNESS = 128

strip = PixelStrip(LED_COUNT, LED_PIN)
strip.begin()

# Set all LEDs to red
for i in range(LED_COUNT):
    strip.setPixelColor(i, Color(255, 0, 0))
strip.show()
time.sleep(2)

# Set all LEDs to green
for i in range(LED_COUNT):
    strip.setPixelColor(i, Color(0, 255, 0))
strip.show()
time.sleep(2)

# Clear
for i in range(LED_COUNT):
    strip.setPixelColor(i, Color(0, 0, 0))
strip.show()
```

Run: `sudo python3 test_leds.py`

## Weatherproofing

For outdoor installations:

1. **Use IP65 or IP67 rated LED strips**
2. **Protect connections**:
   - Use heat shrink tubing
   - Apply silicone sealant
   - Use waterproof connectors
3. **Protect controllers**:
   - Use weatherproof enclosures
   - Ensure ventilation for heat
   - Keep above ground level
4. **Power supplies**:
   - Use outdoor-rated PSUs
   - Or keep PSUs indoors and run DC cables outside

## Mounting

### LED Strips
- Use mounting clips designed for LED strips
- Or use cable ties through mounting holes
- For windows: clear mounting tape or clips
- For eaves: gutter clips or J-channel

### Controllers
- Mount in weatherproof boxes
- Ensure good ventilation
- Keep connectors accessible
- Label all zones clearly

## Safety Checklist

- [ ] All grounds connected together
- [ ] Power supply voltage is 5V DC
- [ ] Current capacity is adequate for LED count
- [ ] No exposed connections outdoors
- [ ] GFCI protection for outdoor outlets
- [ ] Controllers protected from weather
- [ ] No data wires longer than 3 meters without amplification
- [ ] Proper wire gauge for current (18AWG for <10A, 16AWG for <20A)

## Troubleshooting Hardware

### LEDs don't light up
- Check power supply is on
- Check all ground connections
- Verify LED strip polarity (arrow direction)
- Test with simple LED script
- Try different GPIO pin

### LEDs flicker or glitch
- Add 470Ω resistor between level shifter and LED data
- Add 1000µF capacitor across power supply
- Shorten data wire
- Check ground connections

### Colors wrong
- Check if LEDs are RGB vs GRB order (WS2812B = GRB)
- Adjust in code if needed
- Could be voltage drop - add power injection

### First few LEDs wrong, rest OK
- Add 470Ω resistor on data line
- Reduce distance between Pi and first LED

### Random LEDs light up wrong
- Check power supply capacity
- Add more power injection points
- Check for loose connections

## Recommended Suppliers

- **Adafruit**: High quality, US-based, great docs
- **SparkFun**: Similar to Adafruit
- **BTF-Lighting** (Amazon): Good value WS2812B strips
- **AliExpress**: Cheapest, but slower shipping
- **DigiKey/Mouser**: Electronic components

## Need Help?

- Post photos of your wiring setup
- Describe exactly what happens
- Include error messages
- Check voltage with multimeter
- Start simple, then add complexity
