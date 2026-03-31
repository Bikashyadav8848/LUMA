# LUMA — Local Universal Multimodal Agent

> **Your private AI assistant that sees your screen, hears your voice, controls your computer, and learns from you — entirely on your device. No cloud. No tracking.**

---

## ✨ Features

| Capability | How It Works |
|---|---|
| 👁️ **Sees your screen** | Captures screenshot → Moondream VLM analyzes UI |
| 🎙️ **Listens to voice** | Whisper (tiny) STT — fast, offline transcription |
| 🤖 **Acts like a human** | PyAutoGUI moves mouse, types, uses hotkeys |
| 💬 **Gives advice** | Speaks back using pyttsx3 (system TTS, no internet) |
| 🧠 **Learns from you** | Stores corrections in local JSON memory file |
| 🔒 **100% private** | All models run on your device via Ollama |

---

## 🚀 Quick Start

```bash
# 1. Make the launcher executable (first time only)
chmod +x start_luma.sh

# 2. Launch LUMA
./start_luma.sh
```

---

## 🗂️ Project Structure

```
System Automate (ML Model)/
│
├── luma.py          ← Main loop (Perceive → Think → Act → Learn)
├── vision.py        ← Screen capture + Moondream VLM analysis
├── voice.py         ← Whisper STT + pyttsx3 TTS
├── brain.py         ← LLaMA reasoning + memory injection
├── memory.py        ← Local JSON experience store
├── automation.py    ← Mouse, keyboard, hotkey control (PyAutoGUI)
├── start_luma.sh    ← One-click launcher
└── luma_memory.json ← Auto-created. Your agent's memory (stays on device)
```

---

## 🤖 Local Models Used

| Purpose | Model | Size |
|---|---|---|
| Screen Vision | `moondream` (via Ollama) | ~828 MB |
| Reasoning | `llama3.2:1b` (via Ollama) | ~1.3 GB |
| Voice STT | `faster-whisper tiny` | ~39 MB (auto-downloaded) |
| Voice TTS | `pyttsx3` / espeak | System — no download |

---

## 🗣️ Example Voice Commands

- *"Open Firefox"* → LUMA clicks the browser icon
- *"What should I do next?"* → LUMA looks at the screen and advises
- *"Type hello world in the text box"* → LUMA types it
- *"Press Control C"* → LUMA executes the hotkey
- **Say "stop" or "quit"** to exit

---

## 🧠 How LUMA Learns

After each action, LUMA asks: *"Did that look correct?"*

- Say **"yes"** → Success is stored in memory
- Say **"no"** → LUMA asks what you wanted; correction is stored
- Future similar commands automatically use this experience

Memory is stored in `luma_memory.json` (local file, plain JSON — readable by you).

---

## ⚙️ Requirements

- Linux (X11 recommended)
- Python 3.10+
- [Ollama](https://ollama.com) installed (auto-installed by launch script)
- Microphone and speakers
- 4 GB+ RAM (8 GB recommended)

---

## 🔒 Privacy Guarantee

- **No API keys required**
- **No data sent to cloud servers**
- **All models run locally via Ollama**
- **Your screen and voice never leave your machine**
