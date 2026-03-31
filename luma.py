"""
LUMA - Local Universal Multimodal Agent
Main orchestrator loop.

Usage:
    python luma.py

Say "stop" or "quit" to exit.
All data stays on your device. No cloud. No tracking.
"""

import re
import time
import sys
import os

# --- Hide annoying Linux ALSA audio spam ---
f = open(os.devnull, 'w')
sys.stderr = f
# -------------------------------------------

from vision import Vision
from voice import Voice
from brain import Brain
from automation import Automation


BANNER = """
╔══════════════════════════════════════════════════════╗
║         L U M A  —  Local Universal Agent            ║
║       👁  Sees your screen  |  🎙 Listens to you     ║
║       🤖 Acts like a human  |  🧠 Learns from you   ║
║              All data stays on YOUR device            ║
╚══════════════════════════════════════════════════════╝
"""


class LUMA:
    def __init__(self):
        print(BANNER)
        print("[LUMA] Initializing components...")

        self.vision     = Vision()
        self.voice      = Voice()
        self.brain      = Brain()
        self.automation = Automation()

        print("[LUMA] All systems ready.\n")

    # ──────────────────────────────────────────────────────────────
    #  Action Parser
    # ──────────────────────────────────────────────────────────────
    def _parse(self, text: str):
        """
        Extract tool name and args from:
            ACTION: CLICK(350, 200)
            ACTION: ADVISE(message here)
        Returns (tool: str, args: str) or (None, None).
        """
        m = re.search(r"ACTION:\s*(\w+)\(([^)]*)\)", text)
        if m:
            return m.group(1).upper(), m.group(2).strip()
        return None, None

    # ──────────────────────────────────────────────────────────────
    #  Action Executor
    # ──────────────────────────────────────────────────────────────
    def _execute(self, tool: str, args: str):
        try:
            if tool == "CLICK":
                parts = [p.strip() for p in args.split(",")]
                x, y = int(parts[0]), int(parts[1])
                self.automation.move_to_and_click(x, y)

            elif tool == "TYPE":
                self.automation.type_text(args)

            elif tool == "HOTKEY":
                keys = [k.strip() for k in args.split(",")]
                self.automation.hotkey(*keys)

            elif tool == "ADVISE":
                self.voice.speak(args)

            elif tool == "WAIT":
                secs = float(args) if args else 1.0
                time.sleep(secs)

            else:
                self.voice.speak(f"I don't know how to {tool}.")

        except Exception as e:
            self.voice.speak(f"Action failed: {str(e)[:50]}")

    # ──────────────────────────────────────────────────────────────
    #  Feedback Loop
    # ──────────────────────────────────────────────────────────────
    def _feedback(self, command: str, vision: str, action_str: str):
        """Ask for feedback and learn from the answer."""
        self.voice.speak("Did that look correct? Say 'yes', 'no', or skip.")
        feedback_raw = self.voice.listen(duration=4)

        if not feedback_raw:
            # No response — assume okay
            self.brain.learn(command, vision, action_str, "No feedback given")
            return

        if any(w in feedback_raw.lower() for w in ["no", "wrong", "bad", "incorrect"]):
            self.voice.speak("I'm sorry. What should I have done instead?")
            correction = self.voice.listen(duration=6)
            if correction:
                self.brain.learn(command, vision, action_str, f"Correction: {correction}")
                self.voice.speak("Noted. I'll remember that.")
            else:
                self.brain.learn(command, vision, action_str, "User said it was wrong")
        else:
            self.brain.learn(command, vision, action_str, "Success")
            self.voice.speak("Great!")

    # ──────────────────────────────────────────────────────────────
    #  Main Loop
    # ──────────────────────────────────────────────────────────────
    def run(self):
        self.voice.speak(
            "LUMA is ready. Tell me what to do, or ask what you should do next."
        )

        while True:
            # ── 1. Listen ──────────────────────────────────────────
            command = self.voice.listen(duration=6)

            if not command:
                continue  # silence — keep listening

            if any(w in command.lower() for w in ["stop", "quit", "exit", "goodbye"]):
                self.voice.speak("Goodbye! LUMA is shutting down.")
                sys.exit(0)

            # ── 2. See ─────────────────────────────────────────────
            self.voice.speak("Let me check your screen.")
            vision_ctx = self.vision.analyze_screen(
                "Briefly describe the current application and visible UI elements in 2 sentences."
            )
            print(f"[Vision] {vision_ctx[:120]}...")

            # ── 3. Think ───────────────────────────────────────────
            self.voice.speak("Planning...")
            action_text = self.brain.think(command, vision_ctx)
            print(f"[Brain] {action_text}")

            # ── 4. Act ─────────────────────────────────────────────
            tool, args = self._parse(action_text)
            if tool:
                action_str = f"{tool}({args})"
                
                if tool == "ADVISE":
                    # Advise is safe to speak without permission
                    self._execute(tool, args)
                    self.brain.learn(command, vision_ctx, action_str, "Success")
                else:
                    # DANGEROUS ACTION: Require confirmation!
                    self.voice.speak(f"I am planning to use {tool}. Say 'yes' to confirm or 'no' to cancel.", wait=True)
                    confirmation = self.voice.listen(duration=4)
                    
                    if confirmation and "yes" in confirmation.lower():
                        self.voice.speak(f"Executing: {tool}")
                        self._execute(tool, args)
                        self.brain.learn(command, vision_ctx, action_str, "User confirmed Success")
                    else:
                        self.voice.speak("Canceled.")
                        self.brain.learn(command, vision_ctx, action_str, "User canceled the action")
            else:
                # LLM gave a narrative — just speak it
                self.voice.speak(action_text[:120])
                action_str = f"ADVISE({action_text[:60]})"
                self.brain.learn(command, vision_ctx, action_str, "Spoke narrative")


# ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    luma = LUMA()
    luma.run()
