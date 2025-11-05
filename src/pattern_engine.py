"""
Pattern Engine - Generates LED patterns that react to audio
"""

import numpy as np
import time
from typing import Dict, List, Tuple
from src.zone_manager import ZoneManager, Zone
from src.led_controller import hsv_to_rgb


class Pattern:
    """Base class for LED patterns"""

    def __init__(self, zone: Zone):
        self.zone = zone
        self.time_offset = 0

    def update(self, dt: float, beat_detected: bool, audio_features: Dict):
        """Update pattern - override in subclasses"""
        pass


class WavePattern(Pattern):
    """Moving wave pattern"""

    def __init__(self, zone: Zone, speed: float = 2.0):
        super().__init__(zone)
        self.speed = speed
        self.position = 0

    def update(self, dt: float, beat_detected: bool, audio_features: Dict):
        self.position += dt * self.speed

        # React to beats
        if beat_detected:
            self.speed = 5.0
        else:
            self.speed = max(2.0, self.speed * 0.95)

        # Create wave effect
        for i in range(self.zone.num_leds):
            # Calculate wave position
            wave = np.sin((i / self.zone.num_leds) * 4 * np.pi + self.position * 2)
            wave = (wave + 1) / 2  # Normalize to 0-1

            # Mix colors based on wave position
            color_index = int(wave * len(self.zone.color_scheme))
            color_index = min(color_index, len(self.zone.color_scheme) - 1)
            base_color = self.zone.color_scheme[color_index]

            # Apply brightness modulation
            brightness = 0.3 + 0.7 * wave
            brightness *= (0.8 + 0.2 * audio_features.get('normalized_energy', 1.0))

            color = tuple(int(c * brightness) for c in base_color)
            self.zone.set_pixel(i, color)


class PulsePattern(Pattern):
    """Pulsing pattern that reacts to beats"""

    def __init__(self, zone: Zone):
        super().__init__(zone)
        self.brightness = 0.0
        self.pulse_speed = 0

    def update(self, dt: float, beat_detected: bool, audio_features: Dict):
        # Trigger pulse on beat
        if beat_detected:
            self.brightness = 1.0
            self.pulse_speed = 5.0

        # Fade out
        self.brightness = max(0, self.brightness - dt * self.pulse_speed)
        self.pulse_speed = max(2.0, self.pulse_speed * 0.9)

        # Add ambient energy-based brightness
        energy = audio_features.get('normalized_energy', 0)
        total_brightness = self.brightness * 0.7 + energy * 0.3

        # Fill zone with pulsing color
        for i, base_color in enumerate(self.zone.color_scheme):
            color = tuple(int(c * total_brightness) for c in base_color)
            # Distribute colors across zone
            start_idx = (i * self.zone.num_leds) // len(self.zone.color_scheme)
            end_idx = ((i + 1) * self.zone.num_leds) // len(self.zone.color_scheme)
            for j in range(start_idx, end_idx):
                self.zone.set_pixel(j, color)


class SparklePattern(Pattern):
    """Random sparkle pattern"""

    def __init__(self, zone: Zone, density: float = 0.1):
        super().__init__(zone)
        self.density = density
        self.sparkles = {}  # LED index -> brightness

    def update(self, dt: float, beat_detected: bool, audio_features: Dict):
        # Increase sparkle density on beat
        current_density = self.density
        if beat_detected:
            current_density *= 3

        # Add new sparkles
        num_new_sparkles = int(self.zone.num_leds * current_density * dt)
        for _ in range(num_new_sparkles):
            led = np.random.randint(0, self.zone.num_leds)
            self.sparkles[led] = 1.0

        # Update existing sparkles
        to_remove = []
        for led, brightness in self.sparkles.items():
            # Fade out
            new_brightness = brightness - dt * 2.0
            if new_brightness <= 0:
                to_remove.append(led)
            else:
                self.sparkles[led] = new_brightness

        # Remove dead sparkles
        for led in to_remove:
            del self.sparkles[led]

        # Clear zone
        self.zone.clear()

        # Draw sparkles
        for led, brightness in self.sparkles.items():
            color = self.zone.get_color(np.random.randint(0, len(self.zone.color_scheme)))
            color = tuple(int(c * brightness) for c in color)
            self.zone.set_pixel(led, color)


class RainbowPattern(Pattern):
    """Rainbow cycle pattern"""

    def __init__(self, zone: Zone, speed: float = 1.0):
        super().__init__(zone)
        self.speed = speed
        self.hue_offset = 0

    def update(self, dt: float, beat_detected: bool, audio_features: Dict):
        self.hue_offset += dt * self.speed * 0.1

        # Speed up on beat
        if beat_detected:
            self.speed = 3.0
        else:
            self.speed = max(1.0, self.speed * 0.95)

        # Create rainbow
        for i in range(self.zone.num_leds):
            hue = (i / self.zone.num_leds + self.hue_offset) % 1.0
            saturation = 1.0
            value = 0.5 + 0.5 * audio_features.get('normalized_energy', 0.5)
            color = hsv_to_rgb(hue, saturation, value)
            self.zone.set_pixel(i, color)


class PatternEngine:
    """Manages patterns for all zones"""

    def __init__(self, zone_manager: ZoneManager, pattern_config: Dict):
        """
        Initialize pattern engine

        Args:
            zone_manager: Zone manager instance
            pattern_config: Pattern configuration dictionary
        """
        self.zone_manager = zone_manager
        self.pattern_config = pattern_config
        self.patterns: Dict[str, Pattern] = {}

        # Pattern factory
        self.pattern_types = {
            'wave': WavePattern,
            'pulse': PulsePattern,
            'sparkle': SparklePattern,
            'rainbow': RainbowPattern
        }

        # Create patterns for each zone
        for zone in zone_manager.get_all_zones():
            pattern_name = zone.default_pattern
            pattern_class = self.pattern_types.get(pattern_name, WavePattern)
            self.patterns[zone.name] = pattern_class(zone)

        self.last_update_time = time.time()

        print(f"✓ Pattern engine initialized with {len(self.patterns)} patterns")

    def update(self, beat_detected: bool, audio_features: Dict):
        """
        Update all patterns

        Args:
            beat_detected: Whether a beat was detected
            audio_features: Audio feature dictionary
        """
        current_time = time.time()
        dt = current_time - self.last_update_time
        self.last_update_time = current_time

        # Update each zone's pattern
        for zone in self.zone_manager.get_all_zones():
            pattern = self.patterns.get(zone.name)
            if pattern:
                pattern.update(dt, beat_detected, audio_features)

        # Update LED controller
        self.zone_manager.update_leds()

    def set_pattern(self, zone_name: str, pattern_name: str):
        """Change the pattern for a specific zone"""
        zone = self.zone_manager.get_zone(zone_name)
        if zone and pattern_name in self.pattern_types:
            pattern_class = self.pattern_types[pattern_name]
            self.patterns[zone_name] = pattern_class(zone)
            print(f"Changed {zone_name} to {pattern_name} pattern")

    def get_available_patterns(self) -> List[str]:
        """Get list of available pattern names"""
        return list(self.pattern_types.keys())
