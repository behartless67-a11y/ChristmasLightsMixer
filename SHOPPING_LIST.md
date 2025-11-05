# Shopping List

Complete shopping guide with specific product recommendations.

## 🛒 Budget Test Setup (~$100-150)

### Core Components

#### 1. Raspberry Pi Controller
**Option A: Budget**
- Raspberry Pi Zero 2 W - $15
- Official power supply (5V 2.5A USB-C) - $8
- 32GB MicroSD card - $8
- **Subtotal: $31**

**Option B: Recommended**
- Raspberry Pi 4 (2GB RAM) - $45
- Official power supply (5V 3A USB-C) - $8
- 32GB MicroSD card (Class 10) - $8
- **Subtotal: $61**

Search terms: "Raspberry Pi 4 2GB", "Raspberry Pi official power supply"

#### 2. LED Strip (Test Length)
- WS2812B LED Strip, 5 meters (16.4 ft)
- 30 LEDs/meter = 150 total LEDs
- IP65 waterproof rating
- 5V, comes with adhesive backing
- $15-25

Search terms: "WS2812B 5m 30 LED/m IP65", "NeoPixel strip 5m"

Recommended sellers:
- BTF-Lighting (Amazon)
- Adafruit (if buying domestically)
- AliExpress (cheapest, slower)

#### 3. Power Supply for LEDs
- 5V DC power supply
- 10A (50W) minimum for 150 LEDs
- Barrel jack or screw terminals
- $12-18

Search terms: "5V 10A power supply LED", "5V 50W power adapter"

**Important:** Calculate: (# of LEDs × 0.06A) = Required Amps
- 150 LEDs = 9A minimum → Buy 10A supply

#### 4. Logic Level Shifter
- Bi-directional 3.3V ↔ 5V level shifter
- 4-channel (only need 1 channel)
- $1-3 each (buy 2-3 as spares)

Search terms: "logic level converter 3.3V 5V", "bi-directional level shifter"

Common models:
- SparkFun BOB-12009
- Adafruit 757
- Generic 4-channel shifter boards

#### 5. Wiring & Connectors
- Breadboard (400 points) - $5
- Jumper wires (male-to-female, 40pc) - $5
- Optional: JST 3-pin connectors for LED strips - $5

Search terms: "solderless breadboard", "dupont jumper wires kit"

### Optional but Recommended
- USB Audio interface (better audio quality) - $8-15
- Weatherproof project box (if going outside) - $10-15
- Heat shrink tubing - $5
- Extra power cables/adapters - $5-10

### Test Setup Total
**Minimum: $75-90**
**Recommended: $110-140**

---

## 🏠 Full Scale Setup (400 ft / ~122m)

### Planning Your Installation

For 400 feet with 60 LEDs/meter:
- 122 meters × 60 LEDs/m = **7,320 LEDs total**
- Split into 4 zones = ~1,830 LEDs per zone
- Each zone needs its own controller (ESP32)

### Controllers

#### Main Controller
- Raspberry Pi 4 (4GB or 8GB RAM) - $65-85
- Power supply (5V 3A) - $10
- 64GB MicroSD card - $12
- Ethernet cable (for reliability) - $8
- **Subtotal: $95-115**

#### Zone Controllers (×4)
- ESP32 DevKit (38-pin) - $8 each × 4 = $32
- USB cables for programming - $2 each × 4 = $8
- Small project boxes - $3 each × 4 = $12
- **Subtotal: $52**

Search terms: "ESP32-WROOM-32 development board", "ESP32 devkit"

### LED Strips

For 400 ft (122m) of WS2812B:
- Option 1: Buy 5m rolls
  - Need: 24 rolls of 5m
  - 60 LEDs/meter preferred (brighter, smoother)
  - IP65 or IP67 for outdoor
  - Cost: $20-30 per roll × 24 = $480-720

- Option 2: Buy in bulk (100m+)
  - Custom order from manufacturer
  - Better price per meter
  - Cost: ~$4-5 per meter × 122m = $488-610

Search terms: "WS2812B 5m 60LED/m IP65 bulk"

**Recommended:** Start with 2-3 rolls (10-15m) to test, then bulk order

### Power Supplies

Power calculation:
- 7,320 LEDs × 60mA = 439A maximum
- Realistic usage: ~30% = 132A
- **Plan for: 180A to have headroom**

#### Recommended Setup: 3× 60A Power Supplies
- MeanWell LRS-350-5 (70A, 350W) - $50 each × 3 = $150
- Or equivalent 5V 60A supplies

Search terms: "Meanwell LRS-350-5", "5V 60A power supply LED"

**Alternative:** Multiple smaller supplies (5× 5V 30A = $30-40 each = $150-200)

### Power Distribution

- 18 AWG wire (for power injection) - 100ft roll - $25
- Power connectors (XT60 or Anderson) - $15
- Inline fuses (for safety) - $10
- Wire nuts / terminals - $10
- **Subtotal: $60**

### Mounting & Weatherproofing

- LED mounting clips - 500 pack - $15
- Waterproof boxes for controllers (4×) - $10 each = $40
- Silicone sealant - $8
- Heat shrink tubing kit - $10
- Cable glands (for waterproof entry) - $15
- Zip ties (1000 pack) - $10
- **Subtotal: $98**

### Networking (for distributed control)

- Ethernet switch (5-port) - $15
- Outdoor-rated ethernet cables - $30
- OR: Use WiFi (included in ESP32s)
- **Subtotal: $45 (if using wired)**

### Full Scale Total

| Category | Cost |
|----------|------|
| Controllers | $95-115 |
| Zone controllers (ESP32s) | $52 |
| LED strips (122m) | $490-720 |
| Power supplies | $150 |
| Power distribution | $60 |
| Mounting & weatherproofing | $98 |
| Networking (optional) | $45 |
| Misc & spare parts | $50 |
| **TOTAL** | **$1,040 - $1,290** |

---

## 🎯 Recommended Purchase Plan

### Phase 1: Testing ($110-140)
1. Raspberry Pi 4 (2GB) + power + SD card
2. 5m LED strip (150 LEDs)
3. Logic level shifter
4. 5V 10A power supply
5. Breadboard + wires

**Test everything indoors first!**

### Phase 2: Small Installation ($250-350)
Add:
1. Two more 5m LED strips (for 2-3 zones)
2. Larger power supply (5V 30A)
3. Weatherproof box
4. Mounting hardware

**Install on one section of house**

### Phase 3: Full Scale ($1000+)
Add:
1. ESP32 controllers
2. Bulk LED strips
3. Multiple power supplies
4. Complete mounting system

**Full house installation**

---

## 🏪 Where to Buy

### USA

**Fast Shipping:**
- Amazon (BTF-Lighting for LEDs)
- Adafruit (electronics)
- SparkFun (electronics)
- Digikey (components)
- Mouser (components)

**Best Prices:**
- AliExpress (3-4 week shipping)
- Banggood (electronics)

### Power Supplies
- MeanWell: Direct from manufacturer or:
  - Digikey
  - Mouser
  - Amazon

### Raspberry Pi
- Official distributors:
  - Adafruit
  - SparkFun
  - CanaKit (includes accessories)
  - Micro Center (in-store)

---

## 🔍 Product Search Tips

### LED Strips
Look for these specs:
- ✓ WS2812B or SK6812
- ✓ 30 or 60 LEDs per meter
- ✓ IP65 (water resistant) or IP67 (waterproof)
- ✓ 5V DC
- ✓ Includes adhesive backing
- ✓ Includes power connectors

Avoid:
- ✗ 12V strips (different wiring)
- ✗ Non-addressable RGB strips
- ✗ IP20 rating (not weatherproof)

### Power Supplies
Look for:
- ✓ 5V DC output
- ✓ Regulated/switching supply
- ✓ UL/CE certified
- ✓ Overload protection
- ✓ Screw terminals or barrel jack

Avoid:
- ✗ Unregulated supplies
- ✗ Unknown manufacturers
- ✗ Under-rated amperage

### Controllers
Look for:
- ✓ ESP32 with WiFi
- ✓ 38-pin devkit style
- ✓ USB-C or Micro-USB for programming
- ✓ 3.3V and 5V pins available

---

## 💡 Cost-Saving Tips

1. **Start Small**: Test with $100 setup before spending $1000
2. **Buy in Bulk**: LED strips much cheaper per meter in bulk
3. **AliExpress**: 30-50% cheaper if you can wait 3-4 weeks
4. **Black Friday**: Big savings on electronics
5. **Used Pi**: Raspberry Pi 3B+ works fine, often cheaper used
6. **DIY Level Shifter**: Can use a single transistor + resistors (~$0.50)
7. **Combo Kits**: CanaKit has Pi + power + SD card bundles
8. **Recycle**: Use old USB power supplies if they're 5V

---

## ✅ Pre-Purchase Checklist

Before buying LED strips:
- [ ] Calculated total LED count needed
- [ ] Measured installation area
- [ ] Decided on LED density (30 vs 60/meter)
- [ ] Chosen weatherproof rating (IP65 vs IP67)
- [ ] Planned zone divisions

Before buying power supplies:
- [ ] Calculated amperage needed
- [ ] Planned power injection points
- [ ] Confirmed 5V DC output
- [ ] Checked connector types

Before buying controller:
- [ ] Decided on Pi model (Zero vs 4)
- [ ] Checked GPIO pin availability
- [ ] Considered WiFi vs Ethernet
- [ ] Purchased SD card + power supply

---

## 📦 Sample Amazon Shopping Cart

**Budget Test Kit (~$125)**
1. CanaKit Raspberry Pi 4 Basic Kit (2GB) - $60
2. BTF-Lighting WS2812B 5m 30LED/m - $18
3. 5V 10A Power Supply - $16
4. Logic Level Shifter 4-pack - $6
5. Breadboard + Jumper Wire Kit - $12
6. USB Microphone (for audio) - $15

**Total: ~$127**

---

## 🆘 Already Have Some Parts?

### Have: Arduino/ESP32
- You can use this instead of Raspberry Pi!
- Port the Python code to C++ (or use WLED)
- Save $45-65

### Have: Old 5V Phone Chargers
- Can use for powering small LED sections
- Check amperage rating (most are 1-2A)
- Only good for <50 LEDs

### Have: Old Raspberry Pi 3
- Works great! May be slightly slower
- Save $20-30

### Have: LED strips already
- Check if they're WS2812B (addressable)
- Verify 5V (not 12V)
- Count LEDs and update config

---

Need help deciding? Post your:
1. Budget
2. Installation size
3. Location (indoor/outdoor)
4. Parts you already have

And we can recommend the best setup!
