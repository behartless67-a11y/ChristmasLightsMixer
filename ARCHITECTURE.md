# System Architecture

## Overview Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     CHRISTMAS LIGHT SYNC                        │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────┐
│  AUDIO INPUT    │
├─────────────────┤
│ • Spotify       │
│ • Microphone    │───┐
│ • System Audio  │   │
└─────────────────┘   │
                      ▼
              ┌───────────────┐
              │ Audio Engine  │
              ├───────────────┤
              │ • Capture     │
              │ • FFT         │
              │ • Features    │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │Beat Detector  │
              ├───────────────┤
              │ • Energy      │
              │ • Flux        │
              │ • Threshold   │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │Pattern Engine │
              ├───────────────┤
              │ • Wave        │
              │ • Pulse       │
              │ • Sparkle     │
              │ • Rainbow     │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Zone Manager  │
              ├───────────────┤
              │ Zone 1: Win   │
              │ Zone 2: Garage│
              │ Zone 3: Trees │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │LED Controller │
              ├───────────────┤
              │ • RGB Buffer  │
              │ • Hardware IF │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │  WS2812B LEDS │
              │      ✨✨✨   │
              └───────────────┘
```

## Component Details

### 1. Audio Engine Layer

```python
AudioEngine
├── Input: System audio / microphone
├── Process:
│   ├── Capture audio at 44.1kHz
│   ├── Buffer 2048 samples (~46ms)
│   └── Perform FFT
├── Output:
│   ├── Raw audio buffer
│   └── Audio features:
│       ├── Energy (RMS)
│       ├── Normalized energy
│       ├── Bass (20-250 Hz)
│       ├── Mids (250-2000 Hz)
│       └── Highs (2000+ Hz)
```

### 2. Beat Detection Layer

```python
BeatDetector
├── Input: Audio buffer
├── Process:
│   ├── Calculate energy
│   ├── Calculate spectral flux
│   ├── Adaptive thresholding
│   └── Debounce (min interval)
├── Output: Beat detected (boolean)
```

**Algorithm:**
```
1. Energy = RMS of audio buffer
2. Flux = Σ(max(0, spectrum[t] - spectrum[t-1]))
3. Beat = (Energy > Threshold_E) AND (Flux > Threshold_F)
4. Threshold = Mean + (StdDev × Sensitivity)
```

### 3. Pattern Engine Layer

```python
PatternEngine
├── Input:
│   ├── Beat detected
│   ├── Audio features
│   └── Time delta
├── Process:
│   └── For each zone:
│       ├── Get active pattern
│       ├── Update pattern state
│       └── Generate LED colors
├── Output: RGB values per LED
```

**Pattern Interface:**
```python
class Pattern:
    def update(self, dt, beat, features):
        # Update animation state
        # Apply beat triggers
        # Use audio features for reactivity
        # Set LED colors in zone buffer
```

### 4. Zone Management Layer

```python
ZoneManager
├── Zones:
│   ├── Zone 1: "Window"
│   │   ├── LEDs: 0-50
│   │   ├── Pattern: wave
│   │   └── Colors: [red, green, white]
│   │
│   ├── Zone 2: "Garage"
│   │   ├── LEDs: 50-100
│   │   ├── Pattern: pulse
│   │   └── Colors: [blue, white, gold]
│   │
│   └── Zone 3: "Trees"
│       ├── LEDs: 100-150
│       ├── Pattern: sparkle
│       └── Colors: [red, green, gold, white]
│
└── Output: Unified LED buffer
```

### 5. LED Controller Layer

```python
LEDController
├── Input: RGB buffer (N × 3)
├── Hardware Interface:
│   ├── rpi_ws281x (Raspberry Pi)
│   └── Simulation mode (dev)
├── Functions:
│   ├── set_pixel(index, RGB)
│   ├── set_range(start, end, RGB)
│   ├── set_brightness(0-255)
│   └── show() → hardware
└── Output: Physical LED control
```

## Data Structures

### Audio Features Dictionary
```python
{
    "energy": float,              # RMS energy
    "normalized_energy": float,   # Relative to history
    "bass": float,                # 20-250 Hz magnitude
    "mids": float,                # 250-2000 Hz magnitude
    "highs": float,               # 2000+ Hz magnitude
    "total_magnitude": float      # Total spectral energy
}
```

### Zone Configuration
```python
{
    "name": str,                  # Zone name
    "start_led": int,             # First LED index
    "end_led": int,               # Last LED index (exclusive)
    "default_pattern": str,       # Pattern name
    "color_scheme": [str],        # List of hex colors
}
```

### LED Buffer
```python
numpy.ndarray(shape=(num_leds, 3), dtype=uint8)
# [
#   [R, G, B],  # LED 0
#   [R, G, B],  # LED 1
#   ...
# ]
```

## Threading Model

```
Main Thread
├── Audio Callback Thread (PyAudio)
│   └── Fills audio buffer continuously
│
└── Main Loop
    ├── Read audio buffer
    ├── Detect beats
    ├── Update patterns (30-60 FPS)
    └── Update LEDs
```

**Note:** Currently single-threaded except for audio callback.
Future: Could parallelize pattern updates per zone.

## Configuration Flow

```
config.yaml
    ↓
YAML Parser
    ↓
Config Dictionary
    ↓
Component Initialization
    ├── AudioEngine(config['audio'])
    ├── BeatDetector(config['beat_detection'])
    ├── LEDController(config['leds'])
    ├── ZoneManager(config['zones'])
    └── PatternEngine(config['patterns'])
```

## Hardware Interface

```
Software (Python)
    ↓
rpi_ws281x Library
    ↓
PWM / SPI Interface
    ↓
GPIO Pin (18/10/21)
    ↓
Logic Level Shifter (3.3V → 5V)
    ↓
WS2812B LED Data Line
    ↓
Individual LED Controllers
    ↓
RGB LEDs ✨
```

## Timing Analysis

### Per Frame (60 FPS target = 16.6ms budget)

| Component | Time | Notes |
|-----------|------|-------|
| Audio capture | ~0ms | Async callback |
| FFT (2048 samples) | ~1-2ms | NumPy optimized |
| Beat detection | ~0.5ms | Simple calculations |
| Pattern updates (3 zones) | ~2-3ms | Per zone logic |
| LED buffer copy | ~1ms | Memory copy |
| Hardware update | ~5ms | SPI/PWM transfer |
| **Total** | **~10-12ms** | **~60-100 FPS** ✓ |

### Scalability

- 150 LEDs: 60+ FPS ✓
- 500 LEDs: 40+ FPS ✓
- 1000 LEDs: 25+ FPS ✓
- 2000+ LEDs: Use distributed ESP32s

## Error Handling

```python
try:
    # Main loop
except KeyboardInterrupt:
    # User pressed Ctrl+C
    graceful_shutdown()
except AudioException:
    # Audio device error
    fallback_to_simulation()
except HardwareError:
    # LED hardware error
    log_error_continue()
finally:
    # Always cleanup
    stop_audio()
    clear_leds()
```

## Extension Points

### Adding New Patterns
```python
# src/pattern_engine.py
class MyCustomPattern(Pattern):
    def update(self, dt, beat, features):
        # Your logic here
        pass

# Register in PatternEngine
self.pattern_types['custom'] = MyCustomPattern
```

### Adding New Audio Features
```python
# src/audio_engine.py
def get_audio_features(self, audio_data):
    # ... existing features ...

    # Add custom feature
    custom_feature = self.calculate_custom(audio_data)
    features['custom'] = custom_feature
    return features
```

### Adding Web Interface
```python
# web_server.py
from fastapi import FastAPI, WebSocket

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    # Send real-time updates
    # Receive control commands
```

## Performance Optimization

### Current Optimizations
- NumPy vectorized operations
- Pre-allocated buffers (no realloc)
- FFT result caching
- Minimal Python loops
- Direct memory access for LEDs

### Future Optimizations
- Cython compilation for hot paths
- Multi-threaded pattern updates
- GPU acceleration (if available)
- Distributed processing (ESP32 mesh)

## Deployment Architectures

### Simple (Tested)
```
[Raspberry Pi]
    ↓
[LED Strip 1-3 zones]
```

### Advanced (400ft)
```
[Raspberry Pi] ←(Spotify)
    ↓ (WiFi/Ethernet)
    ├─→ [ESP32 #1] → [LEDs Zone 1]
    ├─→ [ESP32 #2] → [LEDs Zone 2]
    ├─→ [ESP32 #3] → [LEDs Zone 3]
    └─→ [ESP32 #4] → [LEDs Zone 4]
```

### Cloud (Future)
```
[Mobile App]
    ↓ (Internet)
[Cloud Server]
    ↓ (MQTT)
[Raspberry Pi]
    ↓
[LEDs]
```

## Security Considerations

- No network services (currently)
- No authentication needed
- Local-only operation
- Future: Add auth for web interface
- Future: Encrypt MQTT if used

## License & Credits

See [README.md](README.md) for full credits and license information.
