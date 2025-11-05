#!/usr/bin/env python3
"""
Test script for audio capture and beat detection
Run this to verify audio is working before running the main program
"""

import time
import sys
from src.audio_engine import AudioEngine
from src.beat_detector import BeatDetector


def main():
    print("🎵 Audio Test - Beat Detection Demo")
    print("=" * 50)
    print("This will capture audio and detect beats.")
    print("Play some music and watch for beat indicators!")
    print("Press Ctrl+C to stop\n")

    # List available audio devices
    print("Available audio devices:")
    audio = AudioEngine()
    audio.list_devices()
    print()

    device_input = input("Enter device number (or press Enter for default): ").strip()
    device = int(device_input) if device_input else None

    # Initialize audio engine and beat detector
    print(f"\nInitializing audio engine (device: {device or 'default'})...")
    audio_engine = AudioEngine(device=device)
    beat_detector = BeatDetector(sensitivity=1.0)

    print("Starting audio capture...")
    audio_engine.start()

    print("\n" + "=" * 50)
    print("Listening for beats... (Ctrl+C to stop)")
    print("=" * 50 + "\n")

    try:
        beat_count = 0
        frame_count = 0
        last_print_time = time.time()

        while True:
            # Get audio data
            audio_data = audio_engine.get_audio_buffer()

            if audio_data is not None:
                # Detect beats
                beat_detected = beat_detector.process(audio_data)

                # Get audio features
                features = audio_engine.get_audio_features(audio_data)

                if beat_detected:
                    beat_count += 1

                frame_count += 1

                # Print status every 0.5 seconds
                current_time = time.time()
                if current_time - last_print_time >= 0.5:
                    # Create visual beat indicator
                    beat_indicator = "🔴 BEAT!" if beat_detected else "⚫"

                    # Create energy bar
                    energy = features.get('normalized_energy', 0)
                    energy_bars = int(energy * 20)
                    energy_bar = "█" * energy_bars + "░" * (20 - energy_bars)

                    # Display
                    print(f"{beat_indicator} | Energy: [{energy_bar}] {energy:.2f} | "
                          f"Bass: {features.get('bass', 0):.0f} | "
                          f"Beats: {beat_count}")

                    last_print_time = current_time

            time.sleep(0.001)

    except KeyboardInterrupt:
        print("\n\n✅ Test complete!")
        print(f"Total beats detected: {beat_count}")
        audio_engine.stop()
        sys.exit(0)


if __name__ == "__main__":
    main()
