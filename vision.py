import os
from PIL import ImageGrab
import ollama

class Vision:
    def __init__(self, model="moondream"):
        self.model = model

    def capture_screen(self, filename="screenshot.png"):
        """Captures the main screen and saves it."""
        try:
            import mss
            import mss.tools
            with mss.mss() as sct:
                monitor = sct.monitors[1]  # 1 is primary monitor, 0 is all monitors
                sct_img = sct.grab(monitor)
                mss.tools.to_png(sct_img.rgb, sct_img.size, output=filename)
                return filename
        except Exception as e:
            print(f"[Vision] mss Capture failed: {e}")
            try:
                from PIL import ImageGrab
                img = ImageGrab.grab()
                img.save(filename)
                return filename
            except Exception as e2:
                print(f"[Vision] PIL Capture failed: {e2}")
                import subprocess
                try:
                    if subprocess.run(['grim', filename], capture_output=True).returncode == 0:
                        return filename
                    if subprocess.run(['scrot', filename], capture_output=True).returncode == 0:
                        return filename
                except Exception as fe:
                    print(f"[Vision] Fallback capture failed: {fe}")
                
                print("[Vision] All captures failed. Creating a dummy black image for fallback.")
                from PIL import Image
                img = Image.new('RGB', (800, 600), color = 'black')
                img.save(filename)
                return filename

    def analyze_screen(self, prompt="What is on the screen and what should the user do next?"):
        """Sends the screenshot to the VLM and returns the description."""
        img_path = self.capture_screen()
        if not img_path:
            return "Error: Could not capture screen."
        
        try:
            response = ollama.generate(
                model=self.model,
                prompt=prompt,
                images=[img_path]
            )
            return response['response']
        except Exception as e:
            return f"Error analyzing screen: {str(e)}"
        finally:
            if img_path and os.path.exists(img_path):
                os.remove(img_path)

if __name__ == "__main__":
    # Test
    v = Vision()
    print("Capturing and analyzing...")
    print(v.analyze_screen())
