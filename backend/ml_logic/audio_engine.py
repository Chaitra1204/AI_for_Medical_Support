"""
Audio Vocal Fatigue Scoring Engine
Extracts biomarkers for detecting sedentary drain and vocal fatigue
Uses librosa for feature extraction (auralis_vfs as fallback)
"""

import librosa
import numpy as np
import soundfile as sf
from typing import Dict, Tuple, Optional
import io
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AudioEngine:
    """
    Audio Processing Engine for Vocal Fatigue Analysis
    Extracts prosody, pitch variance, and energy decline as burnout biomarkers
    """
    
    def __init__(self, sr: int = 16000):
        """
        Initialize audio engine
        
        Args:
            sr: Sample rate (16kHz optimal for speech)
        """
        self.sr = sr
        self.min_duration = 3  # Minimum 3 seconds for valid analysis
        self.max_duration = 120  # Maximum 2 minutes

    def process_audio(self, audio_file: bytes, filename: str = "audio.wav") -> Dict:
        """
        Complete audio processing pipeline
        
        Args:
            audio_file: Audio file bytes (WAV, MP3, etc.)
            filename: Original filename (for type detection)
            
        Returns:
            Dict with vocal fatigue score and biomarkers
        """
        try:
            # Load audio
            audio_data, sr = self._load_audio(audio_file)
            
            # Validate duration
            duration = len(audio_data) / sr
            if duration < self.min_duration:
                logger.warning(f"Audio too short ({duration:.1f}s), minimum 3s required")
                return self._get_default_analysis("Audio too short for analysis")
            
            if duration > self.max_duration:
                logger.warning(f"Audio too long ({duration:.1f}s), truncating to 2 minutes")
                audio_data = audio_data[:self.max_duration * sr]
            
            # Extract features
            features = self.extract_features(audio_data, sr)
            
            # Calculate vocal fatigue score
            fatigue_score = self._calculate_vocal_fatigue_score(features)
            
            # Generate analysis report
            analysis = {
                "vocal_fatigue_score": fatigue_score,
                "score_interpretation": self._interpret_fatigue_score(fatigue_score),
                "duration_seconds": float(duration),
                "biomarkers": features,
                "status": "success"
            }
            
            logger.info(f"Audio analysis complete: Fatigue score {fatigue_score:.2f}")
            return analysis
            
        except Exception as e:
            logger.error(f"Error processing audio: {e}")
            return self._get_default_analysis(str(e))

    def _load_audio(self, audio_file: bytes, sr: int = None) -> Tuple[np.ndarray, int]:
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
        
        try:
            audio_data, sample_rate = librosa.load(io.BytesIO(audio_file), sr=sr)
            return audio_data, sample_rate
        except Exception as e:
            logger.error(f"Failed to load audio: {e}")
            raise

    def extract_features(self, audio_data: np.ndarray, sr: int) -> Dict[str, float]:
        """
        Extract comprehensive vocal biomarkers
        
        Features extracted:
        - Pitch stability (variance in F0)
        - Energy decline (RMS decrease over time)
        - Spectral characteristics (brightness, centroid)
        - Prosody (speech rate, pause duration)
        - Voice quality (jitter, shimmer approximation)
        """
        features = {}
        
        # === PITCH ANALYSIS ===
        # Estimate fundamental frequency (F0)
        f0 = librosa.yin(audio_data, fmin=50, fmax=300, sr=sr)
        valid_f0 = f0[f0 > 0]
        
        if len(valid_f0) > 0:
            features["pitch_mean_hz"] = float(np.mean(valid_f0))
            features["pitch_std"] = float(np.std(valid_f0))
            
            # Pitch stability: lower std = more stable (healthy)
            # Normalize: std=0 stable (score 1.0), std=50 unstable (score 0.0)
            normalized_std = min(features["pitch_std"] / 50.0, 1.0)
            features["pitch_stability"] = float(1.0 - normalized_std)  # 0-1, higher is better
        else:
            features["pitch_mean_hz"] = 0.0
            features["pitch_std"] = 0.0
            features["pitch_stability"] = 0.0
        
        # === ENERGY ANALYSIS ===
        rms = librosa.feature.rms(y=audio_data)[0]
        features["energy_mean_db"] = float(20 * np.log10(np.mean(rms) + 1e-9))
        features["energy_std_db"] = float(20 * np.log10(np.std(rms) + 1e-9))
        
        # Energy decline: compare first half vs second half
        mid_point = len(rms) // 2
        if mid_point > 0:
            first_half_energy = np.mean(rms[:mid_point])
            second_half_energy = np.mean(rms[mid_point:])
            
            # Calculate percentage decline
            if first_half_energy > 0:
                energy_decline = (first_half_energy - second_half_energy) / first_half_energy
                features["energy_decline_percent"] = float(max(0, energy_decline) * 100)
            else:
                features["energy_decline_percent"] = 0.0
        else:
            features["energy_decline_percent"] = 0.0
        
        # === SPECTRAL ANALYSIS ===
        S = librosa.feature.melspectrogram(y=audio_data, sr=sr)
        
        # Spectral centroid (brightness)
        spec_centroid = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
        features["spectral_centroid_hz"] = float(np.mean(spec_centroid))
        
        # Spectral rolloff (high-frequency content)
        spec_rolloff = librosa.feature.spectral_rolloff(S=S, sr=sr)[0]
        features["spectral_rolloff_hz"] = float(np.mean(spec_rolloff))
        
        # === MFCC (Mel-Frequency Cepstral Coefficients) ===
        # Captures voice quality and timbre
        mfcc = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
        features["mfcc_mean"] = float(np.mean(mfcc))
        features["mfcc_std"] = float(np.std(mfcc))
        
        # === VOICE ACTIVITY & PROSODY ===
        # Zero crossing rate (voice activity and attack)
        zcr = librosa.feature.zero_crossing_rate(audio_data)[0]
        features["zero_crossing_rate"] = float(np.mean(zcr))
        
        # Speech rate estimation (via onset detection)
        onset_frames = librosa.onset.onset_detect(y=audio_data, sr=sr)
        audio_duration = len(audio_data) / sr
        features["estimated_words_per_minute"] = float(len(onset_frames) * 60 / audio_duration if audio_duration > 0 else 0)
        
        # === PAUSE ANALYSIS ===
        # Energy-based silence detection
        S_db = librosa.power_to_db(librosa.feature.melspectrogram(y=audio_data, sr=sr), ref=np.max)
        silence_threshold = -40  # dB
        non_silent_frames = np.where(np.max(S_db, axis=0) > silence_threshold)[0]
        
        if len(non_silent_frames) > 0:
            silent_duration = (len(S_db[0]) - len(non_silent_frames)) / (sr / 512)
            features["silence_percent"] = float((len(S_db[0]) - len(non_silent_frames)) / len(S_db[0]) * 100)
        else:
            features["silence_percent"] = 0.0
        
        # === VOICE QUALITY APPROXIMATION (Jitter/Shimmer proxy) ===
        # Using pitch and energy variance as proxies
        if len(valid_f0) > 1:
            # Jitter: pitch perturbation
            f0_diff = np.abs(np.diff(valid_f0))
            features["jitter_percent"] = float(np.mean(f0_diff[f0_diff > 0]) / features["pitch_mean_hz"] * 100) if features["pitch_mean_hz"] > 0 else 0.0
        else:
            features["jitter_percent"] = 0.0
        
        # Shimmer: energy perturbation
        if len(rms) > 1:
            rms_diff = np.abs(np.diff(rms))
            features["shimmer_percent"] = float(np.mean(rms_diff) / np.mean(rms) * 100) if np.mean(rms) > 0 else 0.0
        else:
            features["shimmer_percent"] = 0.0
        
        logger.info(f"Features extracted: {len(features)} biomarkers")
        return features

    def _calculate_vocal_fatigue_score(self, features: Dict[str, float]) -> float:
        """
        Calculate Vocal Fatigue Score (0.0 - 1.0)
        Higher = more fatigue/burnout
        
        Weights:
        - Pitch stability (30%): Low stability = vocal strain
        - Energy decline (30%): Energy loss = fatigue
        - Spectral degradation (20%): High frequency loss = vocal tiredness
        - Voice quality (20%): Higher jitter/shimmer = strain
        """
        if not features:
            return 0.5  # Default to middle if no features
        
        fatigue_components = []
        
        # 1. PITCH STABILITY (30% weight)
        # 0.0-0.5 = unstable (fatigue), 0.5-1.0 = stable (healthy)
        pitch_stability = features.get("pitch_stability", 0.5)
        pitch_fatigue = 1.0 - pitch_stability  # Invert: stable → low fatigue
        fatigue_components.append(("pitch_stability", pitch_fatigue * 0.30))
        
        # 2. ENERGY DECLINE (30% weight)
        # 0-30% = healthy, 30-70% = moderate fatigue, >70% = high fatigue
        energy_decline = features.get("energy_decline_percent", 0.0) / 100.0
        energy_decline = min(energy_decline, 1.0)  # Cap at 1.0
        fatigue_components.append(("energy_decline", energy_decline * 0.30))
        
        # 3. SPECTRAL DEGRADATION (20% weight)
        # Loss of high frequencies indicates vocal tiredness
        spectral_centroid = features.get("spectral_centroid_hz", 3000)
        # Healthy speech: centroid >3500 Hz, fatigued: <2500 Hz
        spectral_fatigue = max(0, (3500 - spectral_centroid) / 1000)  # 0-1 range
        spectral_fatigue = min(spectral_fatigue, 1.0)
        fatigue_components.append(("spectral_degradation", spectral_fatigue * 0.20))
        
        # 4. VOICE QUALITY - Jitter/Shimmer (20% weight)
        # Higher jitter/shimmer = vocal strain and fatigue
        jitter = min(features.get("jitter_percent", 0.0) / 5.0, 1.0)  # Normalize: 5% = max fatigue
        shimmer = min(features.get("shimmer_percent", 0.0) / 5.0, 1.0)
        voice_quality_fatigue = (jitter + shimmer) / 2
        fatigue_components.append(("voice_quality", voice_quality_fatigue * 0.20))
        
        # Calculate total fatigue score
        total_fatigue = sum(score for _, score in fatigue_components)
        
        # Log components for debugging
        logger.debug(f"Fatigue components: {fatigue_components}")
        logger.debug(f"Total fatigue score: {total_fatigue:.2f}")
        
        return float(min(max(total_fatigue, 0.0), 1.0))  # Clamp to 0.0-1.0

    @staticmethod
    def _interpret_fatigue_score(score: float) -> Dict[str, str]:
        """
        Interpret fatigue score and provide insights
        
        Args:
            score: Fatigue score (0.0-1.0)
            
        Returns:
            Dict with interpretation and recommendation
        """
        if score < 0.3:
            return {
                "level": "Low",
                "description": "Vocal patterns indicate low fatigue. Voice is healthy and energetic.",
                "recommendation": "Continue regular activity patterns. Maintain good posture and hydration."
            }
        elif score < 0.5:
            return {
                "level": "Moderate",
                "description": "Some vocal fatigue detected. Possible vocal strain or mild tiredness.",
                "recommendation": "Take regular breaks. Implement micro-movements every hour. Stay hydrated."
            }
        elif score < 0.7:
            return {
                "level": "High",
                "description": "Significant vocal fatigue detected. Clear signs of vocal strain and energy decline.",
                "recommendation": "Urgent: Take 10-15 minute break. Do gentle neck/shoulder stretches. Rest voice if possible."
            }
        else:
            return {
                "level": "Critical",
                "description": "Severe vocal fatigue. This suggests prolonged physical/mental strain.",
                "recommendation": "CRITICAL: Stop work immediately. Take 30+ minute break with movement. Consider professional support."
            }

    def _get_default_analysis(self, error_reason: str) -> Dict:
        """
        Return default analysis when audio processing fails
        """
        return {
            "vocal_fatigue_score": 0.5,
            "score_interpretation": {
                "level": "Inconclusive",
                "description": f"Unable to analyze audio: {error_reason}",
                "recommendation": "Please provide a clear audio recording (3-120 seconds)"
            },
            "duration_seconds": 0.0,
            "biomarkers": {},
            "status": "error",
            "error_reason": error_reason
        }
