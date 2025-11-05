# Raspberry Pi 3 Setup Guide

Complete guide to set up your Raspberry Pi 3 for the Christmas Light Music Sync project.

---

## 🎯 What We're Going to Do

1. Flash Raspberry Pi OS to SD card
2. Configure WiFi and SSH (headless setup)
3. Boot the Pi and connect via SSH
4. Install all software dependencies
5. Transfer project files
6. Test everything
7. Ready for hardware!

**Time Required:** 15-20 minutes

---

## 📋 What You Need

- ✅ Raspberry Pi 3
- ✅ MicroSD card (8GB+)
- ✅ SD card reader (for your PC)
- ✅ Power supply (Micro-USB, 5V 2.5A)
- ✅ WiFi network (or Ethernet cable)
- ✅ Your Windows PC

---

## 🚀 Step 1: Flash SD Card (5 minutes)

### Download Raspberry Pi Imager

1. Go to: https://www.raspberrypi.com/software/
2. Download "Raspberry Pi Imager" for Windows
3. Install it

### Flash the SD Card

1. **Insert SD card** into your PC's card reader

2. **Open Raspberry Pi Imager**

3. **Choose OS:**
   - Click "CHOOSE OS"
   - Select "Raspberry Pi OS (other)"
   - Select "Raspberry Pi OS Lite (64-bit)"
   - *(Lite = no desktop, smaller, faster)*

4. **Choose Storage:**
   - Click "CHOOSE STORAGE"
   - Select your SD card
   - ⚠️ **MAKE SURE it's the right drive - this will erase it!**

5. **Configure Settings (IMPORTANT!):**
   - Click the **⚙️ gear icon** (bottom right)
   - Or press `Ctrl+Shift+X`

   **Set these options:**

   ✅ **Set hostname:** `christmaslights` (or whatever you want)

   ✅ **Enable SSH:**
   - Check "Enable SSH"
   - Select "Use password authentication"

   ✅ **Set username and password:**
   - Username: `pi` (or your choice)
   - Password: (choose a password you'll remember)
   - ⚠️ **Write this down!**

   ✅ **Configure WiFi:**
   - Check "Configure wireless LAN"
   - SSID: (your WiFi network name)
   - Password: (your WiFi password)
   - Wireless LAN country: `US` (or your country)

   ✅ **Set locale settings:**
   - Time zone: (your timezone, e.g., "America/New_York")
   - Keyboard layout: `us` (or your layout)

   ✅ **Click "SAVE"**

6. **Write to SD Card:**
   - Click "WRITE"
   - Confirm (it will erase the SD card)
   - Wait 3-5 minutes for it to write and verify
   - ✅ When done, you'll see "Write Successful!"

7. **Eject SD card safely** from your PC

---

## 🔌 Step 2: First Boot (2 minutes)

1. **Insert SD card** into Raspberry Pi
2. **Connect power** (Micro-USB cable)
3. **(Optional) Connect Ethernet** cable if not using WiFi
4. **Pi will boot** - wait about 60 seconds
   - Red LED = power
   - Green LED = activity (should blink)

---

## 🌐 Step 3: Find Your Pi's IP Address

### Option A: Check Your Router

1. Open your router's admin page (usually 192.168.1.1 or 192.168.0.1)
2. Look for "Connected Devices" or "DHCP Clients"
3. Find device named "christmaslights" (or hostname you chose)
4. Note the IP address (e.g., `192.168.1.100`)

### Option B: Use Network Scanner (Easier)

**Download Advanced IP Scanner (free):**
1. Go to: https://www.advanced-ip-scanner.com/
2. Download and run it
3. Click "Scan"
4. Look for "Raspberry Pi Foundation" in the manufacturer column
5. Note the IP address

### Option C: Use Command (if on same network)

Open PowerShell:
```powershell
ping christmaslights.local
```

If it works, you'll see the IP address!

---

## 💻 Step 4: Connect via SSH (Windows)

### Install SSH Client (if needed)

Windows 10/11 has SSH built-in. Test by opening PowerShell:

```powershell
ssh
```

If you see usage info, you're good! If not:
- Download PuTTY: https://www.putty.org/

### Connect to Your Pi

**Using PowerShell (recommended):**

```powershell
ssh pi@192.168.1.100
```

Replace `192.168.1.100` with your Pi's actual IP address.

**OR using hostname:**

```powershell
ssh pi@christmaslights.local
```

**First time connecting:**
- You'll see: "Are you sure you want to continue connecting?"
- Type: `yes` and press Enter

**Enter password:**
- Type the password you set earlier
- You won't see it as you type (that's normal!)
- Press Enter

**✅ You're in!** You should see:

```
pi@christmaslights:~ $
```

---

## 📦 Step 5: Update System (3 minutes)

Run these commands one at a time:

```bash
# Update package lists
sudo apt update

# Upgrade installed packages (this might take a few minutes)
sudo apt upgrade -y
```

Wait for it to finish. ☕

---

## 🎵 Step 6: Install Dependencies (5 minutes)

Copy and paste this entire block:

```bash
# Install system dependencies
sudo apt install -y python3-pip python3-dev git portaudio19-dev

# Install Python packages
pip3 install numpy scipy pyaudio pyyaml

# Install LED library (for WS2812B control)
sudo pip3 install rpi_ws281x

# Enable audio
sudo raspi-config nonint do_audio 0
```

---

## 📂 Step 7: Get Project Files

### Option A: Clone from GitHub

```bash
cd ~
git clone https://github.com/behartless67-a11y/ChristmasLightsMixer.git
cd ChristmasLightsMixer
```

### Option B: Transfer from Your PC

**On your Windows PC**, open another PowerShell window:

```powershell
# Navigate to your project folder
cd C:\Users\Ben\Desktop\AI_Projects\ChristmasHolidayMusicLights

# Copy everything to Pi (replace IP address!)
scp -r * pi@192.168.1.100:~/ChristmasLightsMixer/
```

Enter your Pi password when prompted.

---

## ⚙️ Step 8: Configure for Your Setup

SSH into your Pi (if not already):

```bash
cd ~/ChristmasLightsMixer
nano config.yaml
```

**Check these settings:**

```yaml
leds:
  type: ws2812b
  gpio_pin: 18           # GPIO 18 (PWM)
  brightness: 128        # 0-255

zones:
  - name: "Test Zone"
    start_led: 0
    end_led: 150         # Matches your 150 LED strip
    default_pattern: "wave"
    color_scheme: ["#FF0000", "#00FF00", "#FFFFFF"]
```

**Save and exit:**
- Press `Ctrl+X`
- Press `Y` to confirm
- Press `Enter`

---

## 🧪 Step 9: Test Audio (Without Hardware)

Test that audio capture will work:

```bash
# List audio devices
python3 -c "from src.audio_engine import AudioEngine; a = AudioEngine(); a.list_devices()"
```

You should see available audio devices. Don't worry if there's not much - we'll test with actual audio later.

---

## ✅ Step 10: Verify Installation

Make setup script executable and run it:

```bash
chmod +x setup.sh
./setup.sh
```

This will verify everything is installed correctly.

**Test the LED controller (simulation mode for now):**

```bash
python3 test_leds.py
```

Follow the prompts. Since you don't have LEDs connected yet, it will run in simulation mode.

---

## 🎉 Success!

Your Raspberry Pi is now ready!

**What's set up:**
- ✅ Raspberry Pi OS configured
- ✅ SSH access working
- ✅ All software dependencies installed
- ✅ Project files on the Pi
- ✅ Configuration file ready
- ✅ Ready for LED hardware!

---

## 📝 Important Info to Save

**Your Pi's Details:**
- Hostname: `christmaslights.local` (or what you set)
- IP Address: `192.168.1.xxx` (what you found)
- Username: `pi`
- Password: (what you set)

**To connect again:**
```powershell
ssh pi@christmaslights.local
```

---

## 🔄 Next Steps

### When LED Hardware Arrives:

1. **SSH into your Pi:**
   ```powershell
   ssh pi@christmaslights.local
   ```

2. **Navigate to project:**
   ```bash
   cd ~/ChristmasLightsMixer
   ```

3. **Connect LEDs** (see [HARDWARE_GUIDE.md](HARDWARE_GUIDE.md))

4. **Run the program:**
   ```bash
   sudo python3 main.py
   ```

5. **Watch the magic!** 🎄✨

---

## 🛠️ Useful Commands

### Reboot Pi:
```bash
sudo reboot
```

### Shutdown Pi:
```bash
sudo shutdown -h now
```

### Update project from GitHub:
```bash
cd ~/ChristmasLightsMixer
git pull
```

### Check Pi temperature:
```bash
vcgencmd measure_temp
```

### Run main program:
```bash
cd ~/ChristmasLightsMixer
sudo python3 main.py
```

---

## 🐛 Troubleshooting

### Can't find Pi on network:

```bash
# On Windows, try:
ping -4 christmaslights.local

# Or scan network:
# Use Advanced IP Scanner
```

### Can't SSH:

1. Make sure Pi is powered on (red LED)
2. Check WiFi credentials were correct
3. Try Ethernet cable instead
4. Reflash SD card and try again

### "Permission denied" when running programs:

Use `sudo`:
```bash
sudo python3 main.py
```

### Want to edit files easily:

Install nano text editor shortcuts:
```bash
# Ctrl+X = exit
# Ctrl+O = save
# Ctrl+K = cut line
# Ctrl+U = paste
```

---

## 🎯 Audio Setup (When Ready)

When you want to test with actual music:

### Option 1: USB Microphone
- Plug USB mic into Pi
- Run test: `python3 test_audio.py`

### Option 2: Stream from PC
- Use VLC on PC to stream to Pi
- Or use Bluetooth speaker connected to Pi

### Option 3: Spotify on Pi
- Install Raspotify
- Stream Spotify directly on Pi

(We can set this up later when you're ready!)

---

## 📚 Resources

- **Raspberry Pi Docs:** https://www.raspberrypi.com/documentation/
- **GPIO Pinout:** https://pinout.xyz/
- **Python GPIO:** https://gpiozero.readthedocs.io/

---

**Your Pi is ready! When hardware arrives, you're minutes away from having lights syncing to music!** 🎄

Questions? Just ask!
