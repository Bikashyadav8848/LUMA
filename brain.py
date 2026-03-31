"""
LUMA Brain Module - Reasoning engine.
Combines voice, vision, and memory to produce tool-call decisions.
"""

import ollama
import re
from memory import Memory


class Brain:
    def __init__(self, model="llama3.2:1b"):
        self.model = model
        self.memory = Memory()
        print(f"[Brain] Using model: {self.model}")

    def think(self, user_command: str, vision_context: str) -> str:
        """
        Reason over the user command + screen context + memories.
        Returns a raw action string from the LLM.
        """
        past_experience = self.memory.format_for_prompt(user_command)

        system_prompt = f"""You are LUMA, a local AI agent that controls a Linux desktop.
You see the screen and can move the mouse, type text, and give voice advice.

=== CURRENT SCREEN STATE ===
{vision_context}

=== USER COMMAND ===
{user_command}

=== PAST EXPERIENCE (learn from this) ===
{past_experience}

=== AVAILABLE TOOLS ===
- CLICK(x, y)         : Left-click at pixel coordinates x, y
- TYPE(text)          : Type text using keyboard
- HOTKEY(key1, key2)  : Press a key combination (e.g., ctrl, c)
- ADVISE(message)     : Speak advice to the user without acting
- WAIT(seconds)       : Wait before next step

=== RULES ===
- Output EXACTLY ONE line starting with: ACTION: <TOOL>(<ARGS>)
- Use integer coordinates for CLICK
- Keep ADVISE messages under 20 words
- If unsure, use ADVISE to ask for clarification
- Do NOT include any explanation, just the ACTION line

Example:
ACTION: CLICK(350, 200)
"""

        try:
            response = ollama.generate(model=self.model, prompt=system_prompt)
            raw = response["response"].strip()
            # Extract just the ACTION line if LLM talks too much
            for line in raw.splitlines():
                if line.strip().startswith("ACTION:"):
                    return line.strip()
            return raw
        except Exception as e:
            return f"ACTION: ADVISE(I encountered an error: {str(e)[:60]})"

    def learn(self, command: str, vision: str, action: str, feedback: str):
        """Store the outcome of an action in memory."""
        self.memory.remember(command, vision, action, feedback)


if __name__ == "__main__":
    b = Brain()
    result = b.think("open the browser", "Desktop with Firefox icon at 200, 300")
    print(result)
