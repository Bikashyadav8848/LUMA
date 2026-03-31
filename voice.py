"""
LUMA Voice Module
- Speech-to-Text using faster-whisper (runs entirely locally)
- Text-to-Speech using native Linux spd-say (Speech Dispatcher) for zero lag
"""

import os
import wave
import subprocess
import threading
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel


class Voice:
    def __init__(self, stt_model_size="tiny", sample_rate=48000):
        self.sample_rate = sample_rate

        # STT: tiny model = fast, low RAM, good enough for commands
        print("[Voice] Loading Whisper STT model (tiny)...")
        # Ensure compute_type is float32 to prevent issues on older CPUs that don't support int8 perfectly
        self.stt = WhisperModel(stt_model_size, device="cpu", compute_type="float32")
        print("[Voice] STT ready.")

    def speak(self, text: str, wait=False):
        """
        Speak text aloud using Speech Dispatcher (spd-say).
        This eliminates python thread lagging and sounding robotic/stuttering.
        """
        print(f"\n[LUMA] {text}")
        try:
            # -w tells it to wait until speech finishes. If not wait, it runs smoothly in background natively.
            # -t female2 selects a clearer voice model, -r sets speed, -p sets pitch.
            if wait:
                subprocess.run(['spd-say', '-t', 'female2', '-r', '-15', '-p', '-10', '-w', text])
            else:
                subprocess.Popen(['spd-say', '-t', 'female2', '-r', '-15', '-p', '-10', text])
        except Exception as e:
            print(f"[Voice] TTS Error: {e}")

    def listen(self, duration: int = 5, silence_threshold: float = 0.05) -> str:
        """
        Record microphone for `duration` seconds and transcribe.
        Returns the transcribed text (stripped).
        """
        print(f"[Voice] 🎙  Listening for {duration} seconds...")
        try:
            recording = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype="float32",
            )
            sd.wait()
        except Exception as e:
            print(f"[Voice] Microphone error: {e}")
            return ""

        # Check if there's any real audio (not just silence)
        rms = float(np.sqrt(np.mean(recording ** 2)))
        if rms < silence_threshold:
            print("[Voice] No audio detected (silence).")
            return ""

        # Save to temp WAV
        tmp = "/tmp/luma_listen.wav"
        with wave.open(tmp, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(self.sample_rate)
            wf.writeframes((recording * 32767).astype(np.int16).tobytes())

        # Transcribe
        segments, _ = self.stt.transcribe(tmp, beam_size=5, language="en")
        text = " ".join(s.text for s in segments).strip()
        if os.path.exists(tmp):
            os.remove(tmp)

        print(f"[User] {text}")
        return text


if __name__ == "__main__":
    v = Voice()
    v.speak("Hello! I am LUMA, your local AI assistant. I am ready.", wait=True)
    result = v.listen(5)
    print(f"Heard: '{result}'")
