import sys
import os

try:
    from voice import Voice
    print("Testing Voice module...")
    v = Voice()
    print("Voice init OK.")
except Exception as e:
    print(f"Voice error: {e}")

try:
    from vision import Vision
    print("Testing Vision module...")
    vi = Vision()
    print("Vision init OK.")
except Exception as e:
    print(f"Vision error: {e}")

try:
    from automation import Automation
    print("Testing Automation module...")
    a = Automation()
    print("Automation init OK.")
except Exception as e:
    print(f"Automation error: {e}")

try:
    from brain import Brain
    print("Testing Brain module...")
    b = Brain()
    print("Brain init OK.")
except Exception as e:
    print(f"Brain error: {e}")

print("Test script complete.")
