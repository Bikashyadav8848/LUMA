import sys
import os

from voice import Voice
from vision import Vision
from brain import Brain

print("--- Starting Execution Test ---")

print("1. Testing Voice Listen...")
try:
    v = Voice()
    text = v.listen(duration=2)
    print(f"Heard: '{text}'")
except Exception as e:
    print(f"Voice Listen Error: {e}")

print("2. Testing Vision Analyze...")
try:
    vi = Vision()
    ctx = vi.analyze_screen()
    print(f"Vision seen: '{ctx}'")
except Exception as e:
    print(f"Vision Analyze Error: {e}")

print("3. Testing Brain Think...")
try:
    b = Brain()
    plan = b.think("open browser", "desktop with firefox")
    print(f"Brain planned: '{plan}'")
except Exception as e:
    print(f"Brain Think Error: {e}")

print("--- Execution Test Complete ---")
