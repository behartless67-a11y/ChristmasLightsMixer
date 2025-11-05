#!/usr/bin/env python3
"""
Test script for LED controller
Run this to verify LEDs are working before running the main program
"""

import time
import sys
from src.led_controller import LEDController, hsv_to_rgb


def main():
    print("💡 LED Test Script")
    print("=" * 50)
    print("This will test your LED strip with various patterns.")
    print("Press Ctrl+C to stop\n")

    # Get LED configuration from user
    num_leds = input("Number of LEDs (default: 150): ").strip()
    num_leds = int(num_leds) if num_leds else 150

    gpio_pin = input("GPIO pin (default: 18): ").strip()
    gpio_pin = int(gpio_pin) if gpio_pin else 18

    brightness = input("Brightness 0-255 (default: 128): ").strip()
    brightness = int(brightness) if brightness else 128

    print(f"\nInitializing LED controller...")
    print(f"  LEDs: {num_leds}")
    print(f"  GPIO: {gpio_pin}")
    print(f"  Brightness: {brightness}")

    controller = LEDController(
        led_type="ws2812b",
        gpio_pin=gpio_pin,
        num_leds=num_leds,
        brightness=brightness
    )

    controller.start()
    print("\n✅ LED controller started\n")

    try:
        # Test 1: Solid Colors
        print("Test 1: Solid Colors")
        print("-" * 50)

        colors = [
            ("Red", (255, 0, 0)),
            ("Green", (0, 255, 0)),
            ("Blue", (0, 0, 255)),
            ("White", (255, 255, 255)),
            ("Yellow", (255, 255, 0)),
            ("Cyan", (0, 255, 255)),
            ("Magenta", (255, 0, 255)),
        ]

        for color_name, color in colors:
            print(f"  {color_name}...")
            for i in range(num_leds):
                controller.set_pixel(i, color)
            controller.show()
            time.sleep(1)

        # Test 2: Rainbow
        print("\nTest 2: Rainbow Cycle (5 seconds)")
        print("-" * 50)

        start_time = time.time()
        while time.time() - start_time < 5:
            offset = (time.time() - start_time) * 0.2
            for i in range(num_leds):
                hue = (i / num_leds + offset) % 1.0
                color = hsv_to_rgb(hue, 1.0, 1.0)
                controller.set_pixel(i, color)
            controller.show()
            time.sleep(0.03)

        # Test 3: Chase
        print("\nTest 3: Color Chase (5 seconds)")
        print("-" * 50)

        start_time = time.time()
        position = 0
        while time.time() - start_time < 5:
            controller.clear()

            # Draw moving dot
            for i in range(5):
                led = (position + i) % num_leds
                brightness = (5 - i) / 5
                color = tuple(int(c * brightness) for c in (255, 0, 255))
                controller.set_pixel(led, color)

            controller.show()
            position = (position + 1) % num_leds
            time.sleep(0.05)

        # Test 4: Sparkle
        print("\nTest 4: Random Sparkle (5 seconds)")
        print("-" * 50)

        import random
        start_time = time.time()
        while time.time() - start_time < 5:
            controller.clear()

            # Random sparkles
            for _ in range(num_leds // 10):
                led = random.randint(0, num_leds - 1)
                color = (255, 255, 255)
                controller.set_pixel(led, color)

            controller.show()
            time.sleep(0.1)

        print("\n✅ All tests complete!")

    except KeyboardInterrupt:
        print("\n\n🛑 Test interrupted")

    finally:
        print("Clearing LEDs...")
        controller.stop()
        print("✅ LED test complete!")


if __name__ == "__main__":
    main()
