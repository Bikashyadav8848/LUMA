import pyautogui
import time

class Automation:
    def __init__(self):
        # Safety: moving to top-left corner will abort
        pyautogui.FAILSAFE = True

    def move_to_and_click(self, x, y):
        """Move mouse to coordinates and click."""
        print(f"Moving to ({x}, {y}) and clicking.")
        pyautogui.moveTo(x, y, duration=0.2)
        pyautogui.click()

    def type_text(self, text, interval=0.1):
        """Type text as if human."""
        print(f"Typing: {text}")
        pyautogui.write(text, interval=interval)

    def press_key(self, key):
        """Press a specific key (e.g., 'enter', 'esc')."""
        print(f"Pressing: {key}")
        pyautogui.press(key)

    def hotkey(self, *args):
        """Execute a hotkey combo (e.g., 'ctrl', 'c')."""
        print(f"Executing hotkey: {args}")
        pyautogui.hotkey(*args)

    def scroll(self, amount):
        """Scroll the mouse wheel."""
        print(f"Scrolling: {amount}")
        pyautogui.scroll(amount)

if __name__ == "__main__":
    # Test
    a = Automation()
    a.move_to_and_click(100, 100)
    a.type_text("Hello World!")
