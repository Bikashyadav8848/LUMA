"""
LUMA Memory Module - Local persistent experience using JSON.
All data stored on device. No cloud. No tracking.
"""

import json
import os
from datetime import datetime


MEMORY_FILE = "luma_memory.json"


class Memory:
    def __init__(self, file=MEMORY_FILE, max_entries=200):
        self.file = file
        self.max_entries = max_entries
        self.entries = self._load()

    def _load(self):
        if os.path.exists(self.file):
            try:
                with open(self.file, "r") as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save(self):
        if len(self.entries) > self.max_entries:
            self.entries = self.entries[-self.max_entries:]
        with open(self.file, "w") as f:
            json.dump(self.entries, f, indent=2)

    def remember(self, command: str, vision: str, action: str, feedback: str):
        """Save an experience entry."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "command": command,
            "vision": vision[:300],  # trim long vision strings
            "action": action,
            "feedback": feedback,
        }
        self.entries.append(entry)
        self._save()
        print(f"[Memory] Saved: {action} -> {feedback}")

    def recall(self, query: str, top_k: int = 5) -> list:
        """
        Simple keyword-based recall from memory.
        Returns recent relevant entries based on word overlap.
        """
        query_words = set(query.lower().split())
        scored = []
        for e in self.entries:
            cmd_words = set(e.get("command", "").lower().split())
            score = len(query_words & cmd_words)
            if score > 0:
                scored.append((score, e))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [e for _, e in scored[:top_k]]

    def get_recent(self, n: int = 5) -> list:
        """Return the last n memory entries."""
        return self.entries[-n:]

    def format_for_prompt(self, query: str) -> str:
        """Format relevant memories for injection into the LLM prompt."""
        relevant = self.recall(query) or self.get_recent(3)
        if not relevant:
            return "No past experience yet."
        lines = []
        for e in relevant:
            lines.append(
                f"- Command: '{e['command']}' | Action: {e['action']} | Feedback: {e['feedback']}"
            )
        return "\n".join(lines)


if __name__ == "__main__":
    m = Memory()
    m.remember("open firefox", "I see a desktop", "CLICK(200,300)", "Success")
    print(m.format_for_prompt("open browser"))
