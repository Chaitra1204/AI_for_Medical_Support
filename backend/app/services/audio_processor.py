"""
Audio processing service for feature extraction
"""

import librosa
import numpy as np
import soundfile as sf
from typing import Dict, Tuple
import io


class AudioProcessor:
    """
    Extract audio features for vocal fatigue analysis
    Uses librosa for comprehensive audio analysis
    """
    
    def __init__(self, sr: int = 16000):
        """
        Initialize audio processor
        
        Args:
            sr: Sample rate (default 16kHz, suitable for speech)
        """
        self.sr = sr
    
    def load_audio(self, audio_file: bytes, sr: int = None) -> Tuple[np.ndarray, int]:
        """
        Load audio from bytes
        
        Args:
            audio_file: Audio file bytes
            sr: Sample rate (uses self.sr if None)
            
        Returns:
            Tuple of (audio_array, sample_rate)
        """
        if sr is None:
            sr = self.sr
        
        audio_data, sr = librosa.load(io.BytesIO(audio_file), sr=sr)
        return audio_data, sr
    
    def extract_features(self, audio_data: np.ndarray, sr: int) -> Dict[str, float]:
        """
        Extract comprehensive audio features
        
        Returns dict with:
            - pitch_mean_hz: Average pitch frequency
            - pitch_stability: Consistency of pitch (0-1)
            - energy_db: RMS energy in decibels
            - energy_decline: % energy reduction (fatigue indicator)
            - speech_rate_wpm: Words per minute (estimated)
            - mfcc_mean: Mel-frequency cepstral coefficients
            - spectral_centroid: Brightness of sound
            - zero_crossing_rate: Attack/transient rate
        """
        features = {}
        
        # Pitch analysis using librosa (fundamental frequency estimation)
        f0 = librosa.yin(audio_data, fmin=50, fmax=300, sr=sr)
        valid_f0 = f0[f0 > 0]
        features['pitch_mean_hz'] = float(np.mean(valid_f0)) if len(valid_f0) > 0 else 0.0
        features['pitch_stability'] = float(1.0 - np.std(valid_f0) / np.mean(valid_f0)) if len(valid_f0) > 1 else 0.0
        
        # Energy analysis
        rms = librosa.feature.rms(y=audio_data)[0]
        features['vocal_energy_db'] = float(20 * np.log10(np.mean(rms) + 1e-9))
        
        # Energy decline (comparing first half vs second half)
        mid_point = len(rms) // 2
        first_half_energy = np.mean(rms[:mid_point])
        second_half_energy = np.mean(rms[mid_point:])
        energy_decline = (first_half_energy - second_half_energy) / (first_half_energy + 1e-9)
        features['energy_decline_percent'] = float(max(0, energy_decline) * 100)
        
        # Spectral features
        S = librosa.feature.melspectrogram(y=audio_data, sr=sr)
        spectral_centroid = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
        features['spectral_centroid'] = float(np.mean(spectral_centroid))
        
        # MFCC (Mel-Frequency Cepstral Coefficients)
        mfcc = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
        features['mfcc_mean'] = float(np.mean(mfcc))
        
        # Zero crossing rate (voice activity)
        zcr = librosa.feature.zero_crossing_rate(audio_data)[0]
        features['zero_crossing_rate'] = float(np.mean(zcr))
        
        # Estimated speech rate (words per minute)
        # Rough estimate based on onset detection
        onset_frames = librosa.onset.onset_detect(y=audio_data, sr=sr)
        audio_duration_seconds = len(audio_data) / sr
        estimated_wpm = float(len(onset_frames) * 60 / audio_duration_seconds if audio_duration_seconds > 0 else 0)
        features['speech_rate_wpm'] = estimated_wpm
        
        return features
    
    def calculate_vocal_fatigue_score(self, features: Dict[str, float]) -> float:
        """
        Calculate vocal fatigue score (0-100)
        Higher = more fatigue
        
        Indicators:
        - Low pitch stability (<0.5) = vocal strain
        - High energy decline (>30%) = loss of vocal power
        - Elevated zero crossing rate = voice instability
        """
        fatigue_score = 0.0
        
        # Pitch stability contribution (40% weight)
        pitch_stability = features.get('pitch_stability', 0.5)
        fatigue_score += (1.0 - pitch_stability) * 40
        
        # Energy decline contribution (40% weight)
        energy_decline = features.get('energy_decline_percent', 0.0) / 100.0
        fatigue_score += energy_decline * 40
        
        # Zero crossing rate contribution (20% weight)
        # Normal speech: 0.05-0.15, fatigue: elevated
        zcr = features.get('zero_crossing_rate', 0.1)
        zcr_normalized = min(zcr / 0.2, 1.0)  # Normalize to 0-1
        fatigue_score += zcr_normalized * 20
        
        return min(100.0, max(0.0, fatigue_score))


# Example usage
if __name__ == "__main__":
    processor = AudioProcessor()
    
    # Load audio file
    audio_data, sr = processor.load_audio(open("sample.wav", "rb").read())
    
    # Extract features
    features = processor.extract_features(audio_data, sr)
    print("Audio Features:", features)
    
    # Calculate fatigue
    fatigue = processor.calculate_vocal_fatigue_score(features)
    print(f"Vocal Fatigue Score: {fatigue:.1f}/100")
