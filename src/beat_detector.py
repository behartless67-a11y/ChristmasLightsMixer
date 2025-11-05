"""
Beat Detector - Detects beats in audio using onset detection
"""

import numpy as np
from typing import Optional
from collections import deque


class BeatDetector:
    """Real-time beat detection using energy and spectral flux"""

    def __init__(self, sensitivity: float = 1.0, min_beat_interval: float = 0.1):
        """
        Initialize beat detector

        Args:
            sensitivity: Detection sensitivity (0.0 - 2.0)
            min_beat_interval: Minimum time between beats in seconds
        """
        self.sensitivity = sensitivity
        self.min_beat_interval = min_beat_interval

        # History for analysis
        self.energy_history = deque(maxlen=50)
        self.spectral_flux_history = deque(maxlen=50)
        self.last_beat_time = 0
        self.prev_spectrum = None

        # Beat statistics
        self.beat_count = 0
        self.total_time = 0

    def process(self, audio_data: np.ndarray, current_time: Optional[float] = None) -> bool:
        """
        Process audio data and detect if a beat occurred

        Args:
            audio_data: Audio buffer as numpy array
            current_time: Current time in seconds (uses time counter if None)

        Returns:
            True if beat detected, False otherwise
        """
        import time
        if current_time is None:
            current_time = time.time()

        # Calculate energy
        energy = np.sqrt(np.mean(audio_data ** 2))
        self.energy_history.append(energy)

        # Calculate spectral flux (change in spectrum)
        spectrum = np.abs(np.fft.rfft(audio_data))

        if self.prev_spectrum is not None:
            # Spectral flux is the sum of positive changes
            flux = np.sum(np.maximum(0, spectrum - self.prev_spectrum))
            self.spectral_flux_history.append(flux)
        else:
            self.spectral_flux_history.append(0)

        self.prev_spectrum = spectrum

        # Need enough history to detect beats
        if len(self.energy_history) < 10:
            return False

        # Check minimum time since last beat
        time_since_beat = current_time - self.last_beat_time
        if time_since_beat < self.min_beat_interval:
            return False

        # Adaptive threshold based on recent history
        avg_energy = np.mean(self.energy_history)
        std_energy = np.std(self.energy_history)
        energy_threshold = avg_energy + (std_energy * self.sensitivity)

        avg_flux = np.mean(self.spectral_flux_history)
        std_flux = np.std(self.spectral_flux_history)
        flux_threshold = avg_flux + (std_flux * self.sensitivity)

        # Beat detected if both energy and flux exceed thresholds
        current_flux = self.spectral_flux_history[-1]
        beat_detected = (energy > energy_threshold) and (current_flux > flux_threshold)

        if beat_detected:
            self.last_beat_time = current_time
            self.beat_count += 1

        return beat_detected

    def get_beat_rate(self) -> float:
        """Get current beat rate in BPM"""
        if self.beat_count < 2:
            return 0.0

        avg_interval = self.total_time / (self.beat_count - 1)
        if avg_interval > 0:
            return 60.0 / avg_interval
        return 0.0

    def reset(self):
        """Reset beat detection state"""
        self.energy_history.clear()
        self.spectral_flux_history.clear()
        self.prev_spectrum = None
        self.last_beat_time = 0
        self.beat_count = 0
