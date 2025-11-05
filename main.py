#!/usr/bin/env python3
"""
Christmas Light Music Sync - Main Entry Point
Real-time audio reactive LED control system
"""

import signal
import sys
import time
import yaml
from pathlib import Path

from src.audio_engine import AudioEngine
from src.beat_detector import BeatDetector
from src.led_controller import LEDController
from src.pattern_engine import PatternEngine
from src.zone_manager import ZoneManager


class ChristmasLightSync:
    """Main application controller"""

    def __init__(self, config_path: str = "config.yaml"):
        """Initialize the Christmas Light Sync system"""
        print("🎄 Christmas Light Music Sync Starting...")

        # Load configuration
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        # Initialize components
        print("Initializing audio engine...")
        self.audio_engine = AudioEngine(
            sample_rate=self.config['audio']['sample_rate'],
            buffer_size=self.config['audio']['buffer_size'],
            device=self.config['audio']['device']
        )

        print("Initializing beat detector...")
        self.beat_detector = BeatDetector(
            sensitivity=self.config['beat_detection']['sensitivity'],
            min_beat_interval=self.config['beat_detection']['min_beat_interval']
        )

        print("Initializing LED controller...")
        self.led_controller = LEDController(
            led_type=self.config['leds']['type'],
            gpio_pin=self.config['leds']['gpio_pin'],
            num_leds=self._get_total_leds(),
            brightness=self.config['leds']['brightness']
        )

        print("Initializing zone manager...")
        self.zone_manager = ZoneManager(
            zones_config=self.config['zones'],
            led_controller=self.led_controller
        )

        print("Initializing pattern engine...")
        self.pattern_engine = PatternEngine(
            zone_manager=self.zone_manager,
            pattern_config=self.config['patterns']
        )

        self.running = False

        # Setup signal handlers for clean shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

    def _get_total_leds(self) -> int:
        """Calculate total number of LEDs from zone configuration"""
        max_led = 0
        for zone in self.config['zones']:
            max_led = max(max_led, zone['end_led'])
        return max_led

    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        print("\n🛑 Shutdown signal received...")
        self.stop()
        sys.exit(0)

    def start(self):
        """Start the light sync system"""
        print("🎵 Starting audio capture...")
        self.audio_engine.start()

        print("💡 Starting LED controller...")
        self.led_controller.start()

        print("✨ Christmas Light Sync is running!")
        print("Press Ctrl+C to stop\n")

        self.running = True
        self._run_loop()

    def _run_loop(self):
        """Main processing loop"""
        frame_count = 0
        last_status_time = time.time()

        while self.running:
            try:
                # Get audio data
                audio_data = self.audio_engine.get_audio_buffer()

                if audio_data is not None:
                    # Detect beats
                    beat_detected = self.beat_detector.process(audio_data)

                    # Get audio features
                    audio_features = self.audio_engine.get_audio_features(audio_data)

                    # Update patterns based on audio
                    self.pattern_engine.update(
                        beat_detected=beat_detected,
                        audio_features=audio_features
                    )

                    # Render to LEDs
                    self.led_controller.show()

                    frame_count += 1

                    # Print status every 2 seconds
                    current_time = time.time()
                    if current_time - last_status_time >= 2.0:
                        fps = frame_count / (current_time - last_status_time)
                        print(f"FPS: {fps:.1f} | Beat: {'🔴' if beat_detected else '⚫'} | "
                              f"Energy: {audio_features.get('energy', 0):.2f}")
                        frame_count = 0
                        last_status_time = current_time

                # Small sleep to prevent CPU spinning
                time.sleep(0.001)

            except Exception as e:
                print(f"Error in main loop: {e}")
                import traceback
                traceback.print_exc()

    def stop(self):
        """Stop the light sync system"""
        self.running = False
        print("Stopping audio engine...")
        self.audio_engine.stop()
        print("Stopping LED controller...")
        self.led_controller.stop()
        print("✅ Shutdown complete")


def main():
    """Main entry point"""
    # Check if config exists
    config_path = Path("config.yaml")
    if not config_path.exists():
        print("❌ Error: config.yaml not found!")
        print("Please create a configuration file first.")
        sys.exit(1)

    # Create and start the system
    sync = ChristmasLightSync(config_path=str(config_path))
    sync.start()


if __name__ == "__main__":
    main()
