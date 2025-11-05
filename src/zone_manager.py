"""
Zone Manager - Manages multiple LED zones
"""

import numpy as np
from typing import List, Dict, Tuple, Optional
from src.led_controller import LEDController, hex_to_rgb


class Zone:
    """Represents a single LED zone"""

    def __init__(self, name: str, start_led: int, end_led: int,
                 default_pattern: str, color_scheme: List[str]):
        """
        Initialize a zone

        Args:
            name: Zone name
            start_led: Starting LED index
            end_led: Ending LED index (exclusive)
            default_pattern: Default pattern name
            color_scheme: List of hex color strings
        """
        self.name = name
        self.start_led = start_led
        self.end_led = end_led
        self.num_leds = end_led - start_led
        self.default_pattern = default_pattern
        self.color_scheme = [hex_to_rgb(c) for c in color_scheme]
        self.current_pattern = default_pattern

        # Zone-specific buffer
        self.buffer = np.zeros((self.num_leds, 3), dtype=np.uint8)

    def set_pixel(self, index: int, color: Tuple[int, int, int]):
        """Set a pixel within this zone"""
        if 0 <= index < self.num_leds:
            self.buffer[index] = color

    def fill(self, color: Tuple[int, int, int]):
        """Fill entire zone with a color"""
        self.buffer[:] = color

    def clear(self):
        """Clear the zone"""
        self.buffer.fill(0)

    def get_color(self, index: int) -> Tuple[int, int, int]:
        """Get a color from the zone's color scheme"""
        return self.color_scheme[index % len(self.color_scheme)]


class ZoneManager:
    """Manages multiple LED zones"""

    def __init__(self, zones_config: List[Dict], led_controller: LEDController):
        """
        Initialize zone manager

        Args:
            zones_config: List of zone configuration dictionaries
            led_controller: LED controller instance
        """
        self.led_controller = led_controller
        self.zones: List[Zone] = []

        # Create zones from configuration
        for zone_config in zones_config:
            zone = Zone(
                name=zone_config['name'],
                start_led=zone_config['start_led'],
                end_led=zone_config['end_led'],
                default_pattern=zone_config['default_pattern'],
                color_scheme=zone_config['color_scheme']
            )
            self.zones.append(zone)

        print(f"✓ Zone manager initialized with {len(self.zones)} zones:")
        for zone in self.zones:
            print(f"  - {zone.name}: LEDs {zone.start_led}-{zone.end_led} ({zone.num_leds} LEDs)")

    def get_zone(self, name: str) -> Optional[Zone]:
        """Get a zone by name"""
        for zone in self.zones:
            if zone.name == name:
                return zone
        return None

    def get_zone_by_index(self, index: int) -> Optional[Zone]:
        """Get a zone by index"""
        if 0 <= index < len(self.zones):
            return self.zones[index]
        return None

    def update_leds(self):
        """Update the LED controller with all zone buffers"""
        for zone in self.zones:
            # Copy zone buffer to LED controller
            for i in range(zone.num_leds):
                led_index = zone.start_led + i
                self.led_controller.set_pixel(led_index, tuple(zone.buffer[i]))

    def clear_all(self):
        """Clear all zones"""
        for zone in self.zones:
            zone.clear()
        self.update_leds()

    def get_all_zones(self) -> List[Zone]:
        """Get all zones"""
        return self.zones

    def get_zone_count(self) -> int:
        """Get number of zones"""
        return len(self.zones)
