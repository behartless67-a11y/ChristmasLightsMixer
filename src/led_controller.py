"""
LED Controller - Controls WS2812B/NeoPixel LEDs
"""

import numpy as np
from typing import Tuple, Optional
import platform


class LEDController:
    """Controls LED strips - supports both real hardware and simulation"""

    def __init__(self, led_type: str, gpio_pin: int, num_leds: int, brightness: int = 128):
        """
        Initialize LED controller

        Args:
            led_type: Type of LED (ws2812b, ws2811, etc.)
            gpio_pin: GPIO pin number
            num_leds: Total number of LEDs
            brightness: Global brightness (0-255)
        """
        self.led_type = led_type
        self.gpio_pin = gpio_pin
        self.num_leds = num_leds
        self.brightness = brightness

        # LED buffer - RGB values for each LED
        self.buffer = np.zeros((num_leds, 3), dtype=np.uint8)

        # Check if we're on a Raspberry Pi
        self.is_raspberry_pi = self._check_raspberry_pi()

        if self.is_raspberry_pi:
            self._init_hardware()
        else:
            print("⚠️  Not running on Raspberry Pi - LED simulation mode")
            self.strip = None

    def _check_raspberry_pi(self) -> bool:
        """Check if running on Raspberry Pi"""
        try:
            with open('/proc/device-tree/model', 'r') as f:
                model = f.read()
                return 'Raspberry Pi' in model
        except:
            return False

    def _init_hardware(self):
        """Initialize hardware LED control"""
        try:
            from rpi_ws281x import PixelStrip, Color

            # LED strip configuration
            LED_FREQ_HZ = 800000  # LED signal frequency in hertz
            LED_DMA = 10          # DMA channel
            LED_INVERT = False    # True to invert the signal

            self.strip = PixelStrip(
                self.num_leds,
                self.gpio_pin,
                LED_FREQ_HZ,
                LED_DMA,
                LED_INVERT,
                self.brightness
            )
            self.strip.begin()
            print(f"✓ Hardware LED controller initialized ({self.num_leds} LEDs on GPIO {self.gpio_pin})")

        except ImportError:
            print("⚠️  rpi_ws281x not installed - LED simulation mode")
            self.strip = None
        except Exception as e:
            print(f"⚠️  Error initializing hardware: {e} - LED simulation mode")
            self.strip = None

    def start(self):
        """Start the LED controller"""
        # Clear all LEDs
        self.clear()
        self.show()

    def stop(self):
        """Stop the LED controller and clear LEDs"""
        self.clear()
        self.show()

    def set_pixel(self, index: int, color: Tuple[int, int, int]):
        """
        Set a single pixel color

        Args:
            index: LED index
            color: RGB tuple (0-255 each)
        """
        if 0 <= index < self.num_leds:
            self.buffer[index] = color

    def set_range(self, start: int, end: int, color: Tuple[int, int, int]):
        """
        Set a range of pixels to the same color

        Args:
            start: Start LED index
            end: End LED index (exclusive)
            color: RGB tuple (0-255 each)
        """
        start = max(0, start)
        end = min(self.num_leds, end)
        self.buffer[start:end] = color

    def set_buffer(self, buffer: np.ndarray):
        """
        Set the entire LED buffer

        Args:
            buffer: numpy array of shape (num_leds, 3) with RGB values
        """
        if buffer.shape == self.buffer.shape:
            self.buffer = buffer.copy()

    def clear(self):
        """Clear all LEDs (set to black)"""
        self.buffer.fill(0)

    def show(self):
        """Update the physical LEDs with the current buffer"""
        if self.strip:
            # Update hardware LEDs
            for i in range(self.num_leds):
                r, g, b = self.buffer[i]
                # Note: rpi_ws281x uses GRB order
                color = (int(r) << 16) | (int(g) << 8) | int(b)
                self.strip.setPixelColor(i, color)
            self.strip.show()
        # If in simulation mode, we could log or visualize here

    def set_brightness(self, brightness: int):
        """
        Set global brightness

        Args:
            brightness: Brightness value (0-255)
        """
        self.brightness = max(0, min(255, brightness))
        if self.strip:
            self.strip.setBrightness(self.brightness)

    def get_num_leds(self) -> int:
        """Get total number of LEDs"""
        return self.num_leds


# Helper functions for color manipulation
def hsv_to_rgb(h: float, s: float, v: float) -> Tuple[int, int, int]:
    """
    Convert HSV color to RGB

    Args:
        h: Hue (0.0 - 1.0)
        s: Saturation (0.0 - 1.0)
        v: Value (0.0 - 1.0)

    Returns:
        RGB tuple (0-255 each)
    """
    if s == 0.0:
        v_int = int(v * 255)
        return (v_int, v_int, v_int)

    i = int(h * 6.0)
    f = (h * 6.0) - i
    p = v * (1.0 - s)
    q = v * (1.0 - s * f)
    t = v * (1.0 - s * (1.0 - f))
    i = i % 6

    if i == 0:
        return (int(v * 255), int(t * 255), int(p * 255))
    if i == 1:
        return (int(q * 255), int(v * 255), int(p * 255))
    if i == 2:
        return (int(p * 255), int(v * 255), int(t * 255))
    if i == 3:
        return (int(p * 255), int(q * 255), int(v * 255))
    if i == 4:
        return (int(t * 255), int(p * 255), int(v * 255))
    if i == 5:
        return (int(v * 255), int(p * 255), int(q * 255))


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """
    Convert hex color string to RGB tuple

    Args:
        hex_color: Hex color string (e.g., "#FF0000" or "FF0000")

    Returns:
        RGB tuple (0-255 each)
    """
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
