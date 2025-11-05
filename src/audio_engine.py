"""
Audio Engine - Captures and processes audio in real-time
"""

import numpy as np
import pyaudio
from typing import Optional, Dict
from collections import deque


class AudioEngine:
    """Captures audio from system and provides audio data for analysis"""

    def __init__(self, sample_rate: int = 44100, buffer_size: int = 2048, device: Optional[int] = None):
        """
        Initialize the audio engine

        Args:
            sample_rate: Audio sample rate in Hz
            buffer_size: Size of audio buffer
            device: Audio device index (None for default)
        """
        self.sample_rate = sample_rate
        self.buffer_size = buffer_size
        self.device = device

        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.audio_buffer = deque(maxlen=self.buffer_size)

        # Audio feature history
        self.energy_history = deque(maxlen=100)

    def start(self):
        """Start audio capture"""
        try:
            self.stream = self.audio.open(
                format=pyaudio.paFloat32,
                channels=1,
                rate=self.sample_rate,
                input=True,
                input_device_index=self.device,
                frames_per_buffer=self.buffer_size,
                stream_callback=self._audio_callback
            )
            self.stream.start_stream()
            print(f"✓ Audio capture started (device: {self.device or 'default'})")
        except Exception as e:
            print(f"❌ Error starting audio capture: {e}")
            print("Tip: Make sure you have a microphone connected or audio input enabled")
            raise

    def stop(self):
        """Stop audio capture"""
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.audio.terminate()

    def _audio_callback(self, in_data, frame_count, time_info, status):
        """Callback for audio stream"""
        if status:
            print(f"Audio stream status: {status}")

        # Convert bytes to numpy array
        audio_data = np.frombuffer(in_data, dtype=np.float32)

        # Store in buffer
        self.audio_buffer.extend(audio_data)

        return (in_data, pyaudio.paContinue)

    def get_audio_buffer(self) -> Optional[np.ndarray]:
        """Get current audio buffer as numpy array"""
        if len(self.audio_buffer) >= self.buffer_size:
            return np.array(list(self.audio_buffer))
        return None

    def get_audio_features(self, audio_data: np.ndarray) -> Dict[str, float]:
        """
        Extract audio features from audio data

        Args:
            audio_data: Audio buffer as numpy array

        Returns:
            Dictionary of audio features
        """
        # Calculate RMS energy
        energy = np.sqrt(np.mean(audio_data ** 2))
        self.energy_history.append(energy)

        # Calculate frequency spectrum using FFT
        fft = np.fft.rfft(audio_data)
        fft_magnitude = np.abs(fft)
        freqs = np.fft.rfftfreq(len(audio_data), 1.0 / self.sample_rate)

        # Split into frequency bands
        # Bass: 20-250 Hz
        # Mids: 250-2000 Hz
        # Highs: 2000+ Hz
        bass_mask = (freqs >= 20) & (freqs < 250)
        mids_mask = (freqs >= 250) & (freqs < 2000)
        highs_mask = (freqs >= 2000)

        bass = np.mean(fft_magnitude[bass_mask]) if np.any(bass_mask) else 0
        mids = np.mean(fft_magnitude[mids_mask]) if np.any(mids_mask) else 0
        highs = np.mean(fft_magnitude[highs_mask]) if np.any(highs_mask) else 0

        # Normalize energy relative to recent history
        avg_energy = np.mean(self.energy_history) if self.energy_history else 1.0
        normalized_energy = energy / avg_energy if avg_energy > 0 else 0

        return {
            "energy": energy,
            "normalized_energy": normalized_energy,
            "bass": float(bass),
            "mids": float(mids),
            "highs": float(highs),
            "total_magnitude": float(np.sum(fft_magnitude))
        }

    def list_devices(self):
        """List all available audio devices"""
        print("\n=== Available Audio Devices ===")
        for i in range(self.audio.get_device_count()):
            info = self.audio.get_device_info_by_index(i)
            print(f"Device {i}: {info['name']}")
            print(f"  Max Input Channels: {info['maxInputChannels']}")
            print(f"  Default Sample Rate: {info['defaultSampleRate']}")
            print()
