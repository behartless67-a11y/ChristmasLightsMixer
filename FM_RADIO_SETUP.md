# FM Radio Broadcasting Setup

**Broadcast your Christmas music to car radios!** 📻🎄

Let neighbors tune in from their cars and hear the music synchronized with your light show!

---

## 🎯 What This Does

When you add FM broadcasting to your Christmas light setup:

1. **Lights sync to music** (already works!)
2. **Music broadcasts on FM radio** (87.5 - 108 MHz)
3. **Neighbors drive by**, see lights dancing
4. **Tune their car radios** to your frequency (e.g., 88.1 FM)
5. **Hear the music** that's controlling the lights
6. **Mind = Blown** 🤯

**Broadcast Range:** 200-1000+ feet depending on transmitter

---

## 📡 How It Works

```
[Music Source - Spotify/Phone]
         ↓
  [Raspberry Pi 3]
         ↓
    [Audio Split]
         ├──→ [Beat Detection] → LED Lights 🎄
         └──→ [FM Transmitter] → Car Radios 📻
```

The same audio that controls the lights gets broadcast on FM radio!

---

## 🛒 Hardware You Need

### Core Components:

**1. FM Transmitter** (~$25-50)
Choose based on range needed:

**Budget Option ($25-30):**
- **Retekess TR508** - Good starter, 300-500ft range
- [Buy on Amazon](https://www.amazon.com/Retekess-Wireless-Broadcast-Transmitter-Station/dp/B088KLF8DJ)

**Recommended ($40-50):**
- **Fail-Safe 0.5W FM Transmitter (FS CZH-05B)** - Up to 1000ft+ range
- Dual mode: 0.5W or 0.1W
- Professional quality
- [Buy on Amazon](https://www.amazon.com/Bundle-Deal-Fail-Safe-Transmitter-Antenna/dp/B0038HXQ76)

**Premium ($60+):**
- **Fail-Safe 1W FM Transmitter (SDA-01A)** - Up to 1 mile range
- Toggle 0.1W to 1.0W
- Best for large neighborhoods
- [Buy on Amazon](https://www.amazon.com/Fail-Safe-Long-Range-Transmitter-SDA-01A/dp/B003VZU41G)

### Supporting Hardware:

**2. Audio Splitter** (~$7-10)
Splits audio to both beat detector AND FM transmitter

- **UGREEN 3.5mm Audio Splitter** (recommended)
- [Buy on Amazon](https://www.amazon.com/UGREEN-Splitter-Extension-Earphone-Compatible/dp/B00LM0ZGK6)
- Gold-plated, high quality, 8 inches

**OR Cable Matters 2-Pack** (backup)
- [Buy on Amazon](https://www.amazon.com/Cable-Matters-2-Pack-Headphone-Splitter/dp/B08HVYSK84)

**3. RCA to 3.5mm Cable** (~$7-10) *(if your transmitter has RCA inputs)*

- **Guy-Tech AV Cable for Raspberry Pi**
- [Buy on Amazon](https://www.amazon.com/Guy-Tech-3-5mm-Audio-Raspberry-Configuration/dp/B0CP8CWC6G)
- 5 feet, gold-plated

**OR Adafruit Cable**
- [Buy on Amazon](https://www.amazon.com/Adafruit-Composite-Video-Raspberry-ADA2881/dp/B06W2JXLSK)

---

## 💰 FM Radio Add-On Cost

| Component | Budget | Recommended | Premium |
|-----------|--------|-------------|---------|
| FM Transmitter | $25 | $45 | $65 |
| Audio Splitter | $8 | $8 | $8 |
| RCA Cable (if needed) | $7 | $7 | $7 |
| **TOTAL** | **$40** | **$60** | **$80** |

**Recommended Setup:** $60 (Fail-Safe 0.5W + splitter + cable)

---

## 🔌 Wiring Setup

### Option A: Simple Setup (What You'll Use)

```
Raspberry Pi 3
    ↓ (3.5mm audio out)
[Audio Splitter] (1 male → 2 female)
    ├──→ Output 1: To computer/beat detector
    └──→ Output 2: To FM Transmitter (3.5mm input)
         ↓
    [FM Antenna]
         ↓
    📻 Broadcasts on 88.1 FM
```

### Step-by-Step Wiring:

1. **Raspberry Pi audio out** (3.5mm jack)
2. **Plug into Audio Splitter** (male end)
3. **Splitter Output 1** → Your audio monitoring/beat detection
4. **Splitter Output 2** → FM Transmitter input (3.5mm or RCA)
5. **Attach antenna** to FM Transmitter
6. **Plug in power** to FM Transmitter
7. **Done!**

---

## ⚙️ Configuration

### 1. Choose Your FM Frequency

**Find an Empty Station:**
- Use your car radio to scan 87.9 - 88.9 FM
- Find a station with only static (empty)
- Common good choices: 88.1, 88.3, 88.5, 88.7 FM

**Set on your FM Transmitter:**
- Most have LCD screen with buttons
- Use +/- buttons to select frequency
- Save/lock the frequency

### 2. Raspberry Pi Audio Setup

Enable audio output on Pi:

```bash
# Edit boot config
sudo nano /boot/config.txt

# Make sure this line is present:
dtparam=audio=on

# Reboot
sudo reboot
```

Test audio output:
```bash
# Play test sound
speaker-test -t wav -c 2

# Should hear sound from 3.5mm jack
```

### 3. Set Audio Output in Your Config

Edit `config.yaml`:

```yaml
audio:
  sample_rate: 44100
  buffer_size: 2048
  device: null  # Uses default (works with splitter)

# FM Broadcasting (for reference)
fm_broadcast:
  enabled: true
  frequency: 88.1  # Your chosen frequency
  transmitter: "Fail-Safe 0.5W"
  range_feet: 1000
```

---

## 🎵 Complete Setup Process

### Step 1: Hardware Connection

1. Attach antenna to FM transmitter
2. Connect audio splitter to Raspberry Pi 3.5mm jack
3. Connect FM transmitter to one splitter output
4. Connect monitoring/headphones to other output (optional)
5. Power on FM transmitter
6. Set frequency (e.g., 88.1 FM)

### Step 2: Software Setup

```bash
# Make sure audio works
python3 test_audio.py

# Run the full system
python3 main.py
```

### Step 3: Test Broadcast

1. Start playing music through your system
2. Walk outside with a portable radio or get in car
3. Tune to your frequency (88.1 FM)
4. **You should hear your music!** 🎉

### Step 4: Adjust Range

**If signal is weak:**
- Increase transmitter power (if adjustable)
- Raise antenna higher
- Move transmitter near window
- Check for interference

**If signal is too strong (causing interference):**
- Lower transmitter power
- Use lower power mode (0.1W instead of 0.5W)

---

## 🪧 Make a Sign!

Print or make a yard sign so people know to tune in:

```
╔══════════════════════════════════╗
║                                  ║
║   🎄 CHRISTMAS LIGHT SHOW 🎄    ║
║                                  ║
║      ★ TUNE YOUR RADIO TO ★     ║
║                                  ║
║            88.1 FM               ║
║                                  ║
║    FOR SYNCHRONIZED MUSIC! 🎵    ║
║                                  ║
╚══════════════════════════════════╝
```

**Sign Ideas:**
- Poster board with markers
- Printed laminated sign
- LED sign with the frequency
- Sandwich board on sidewalk

**Place sign:**
- Front yard near street
- End of driveway
- Visible from cars driving by

---

## ⚖️ Legal & Safety Information

### Is This Legal?

**YES - In most locations!** 📋

**FCC Part 15 Rules (USA):**
- ✅ Low power transmitters under Part 15.239
- ✅ No license required
- ✅ Must not cause harmful interference
- ✅ Must accept any interference received

**Safe Power Levels:**
- ≤ 0.5W (500mW): Generally legal everywhere
- 0.5W - 1W: Check local regulations
- > 1W: May require license in some areas

**Best Practices:**
- Use lowest power that gives you desired range
- Choose empty frequency
- Don't interfere with licensed stations
- Be a good neighbor - reasonable hours only!

### Neighborhood Etiquette

**DO:**
- ✅ Use during reasonable hours (6 PM - 10 PM typically)
- ✅ Choose an empty frequency
- ✅ Keep volume at reasonable level
- ✅ Inform close neighbors about frequency
- ✅ Turn off after your light show hours

**DON'T:**
- ❌ Broadcast late at night
- ❌ Use excessive power
- ❌ Interfere with local stations
- ❌ Play offensive content

---

## 🔧 Troubleshooting

### No Sound on Radio

**Check:**
1. FM transmitter is powered on
2. Antenna is attached
3. Radio is tuned to exact frequency
4. Audio is playing through Pi
5. Splitter is connected correctly
6. FM transmitter has audio input connected

**Test:**
- Try different frequency
- Move closer to transmitter
- Check volume on transmitter (if adjustable)

### Sound is Static/Poor Quality

**Fix:**
1. Raise antenna higher
2. Move transmitter near window
3. Check for interference (try different frequency)
4. Ensure good audio input signal
5. Check all connections are tight

### Neighbors Can't Hear It

**Solutions:**
1. Increase transmitter power (if adjustable)
2. Raise antenna higher
3. Move transmitter to central location
4. Check broadcast range matches transmitter specs
5. Consider upgrading to more powerful transmitter

### Interference with Other Stations

**Fix:**
1. Choose different frequency
2. Reduce power if possible
3. Move antenna away from interference source
4. Ensure frequency is truly empty

---

## 📈 Upgrade Path

### Start Simple ($40-60):
- Retekess or Fail-Safe 0.5W
- 200-500 foot range
- Good for your street

### Upgrade Later ($60-80):
- Fail-Safe 1W transmitter
- 1000+ foot range
- Cover whole neighborhood

### Go Pro ($100+):
- 7W+ transmitter
- Multiple miles range
- Professional antenna
- Weather-protected enclosure

---

## 🎄 Best Practices

### Playlist Tips:

**Good Music for Light Shows:**
- Christmas classics (Jingle Bells, etc.)
- Modern Christmas pop
- Trans-Siberian Orchestra (epic!)
- Electronic Christmas remixes
- Upbeat, high-energy songs

**Avoid:**
- Slow ballads (boring for lights)
- Songs without clear beats
- Offensive lyrics (it's a public broadcast!)

### Schedule:

**Suggested Hours:**
- Weekdays: 6 PM - 9 PM
- Weekends: 6 PM - 10 PM
- Special nights: Extended hours OK

**Announce on sign:**
```
LIGHT SHOW TIMES:
Mon-Fri: 6-9 PM
Sat-Sun: 6-10 PM
Tune to 88.1 FM! 🎄
```

---

## 🚗 Making It Interactive

### Social Media:
- Post your frequency on Facebook/Nextdoor
- Share videos of lights + radio
- Encourage neighbors to drive by

### QR Code Sign:
Create QR code that links to:
- Your frequency (88.1 FM)
- Schedule
- Song playlist
- Behind-the-scenes info

### Guest DJ Nights:
- Let neighbors request songs
- Post phone number or website
- Take requests via text

---

## ✅ Complete Setup Checklist

**Hardware:**
- [ ] FM Transmitter purchased
- [ ] Audio splitter purchased
- [ ] RCA cable (if needed) purchased
- [ ] Antenna included/purchased
- [ ] All cables connected
- [ ] Power to transmitter

**Configuration:**
- [ ] Empty FM frequency found (e.g., 88.1)
- [ ] FM transmitter set to frequency
- [ ] Raspberry Pi audio output enabled
- [ ] Audio splitter tested
- [ ] Broadcast range tested

**Signage:**
- [ ] Yard sign created with frequency
- [ ] Schedule posted
- [ ] Sign visible from street
- [ ] Neighbors informed

**Testing:**
- [ ] Music plays through system
- [ ] Lights sync to music
- [ ] Radio broadcast works
- [ ] Range covers desired area
- [ ] Sound quality is good

**Legal:**
- [ ] Using legal power level (≤0.5-1W)
- [ ] Empty frequency chosen
- [ ] Reasonable broadcast hours
- [ ] No interference caused

---

## 🎁 Final Result

**Your Complete Setup:**
1. 🎄 **Christmas lights** dancing to music
2. 📻 **FM radio broadcasting** same music
3. 🪧 **Yard sign** with frequency
4. 🚗 **Neighbors driving by** enjoying the show
5. 🎵 **Synchronized music** in their cars
6. 😊 **Spread holiday cheer!**

---

**Questions?** Check the main [README.md](README.md) or [HARDWARE_GUIDE.md](HARDWARE_GUIDE.md)

**Ready to buy?** See [SHOPPING_CART.md](SHOPPING_CART.md) for direct links!

🎄📻 Happy Broadcasting! 📻🎄
