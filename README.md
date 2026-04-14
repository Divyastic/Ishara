# Ishara – AI Voice Assistant 🎙️

Ishara is a modular AI-powered voice assistant for Windows, built with Python. It listens for voice commands, handles local system tasks, and uses Google Gemini AI for intelligent conversations.

## Features

- **Wake Word Activation** – Say "Ishara" to activate
- **Local Commands** – Open apps (Notepad, Calculator, VS Code, etc.), get time/date
- **AI-Powered Responses** – Falls back to Google Gemini for general questions
- **Conversation Memory** – Remembers last 10 messages for context-aware replies
- **Hinglish Support** – Responds in Hindi/Hinglish if you speak in it
- **Neural TTS** – Natural-sounding voice using Microsoft Edge Neural TTS
- **Model Fallback** – Tries 4 Gemini models if one is rate-limited

## Tech Stack

- **Speech Recognition** – Google Speech-to-Text via `speech_recognition`
- **Text-to-Speech** – Microsoft Edge Neural TTS (`edge_tts` + `pygame`)
- **AI Brain** – Google Gemini API (`google-genai`)
- **Language** – Python 3.10+

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/your-username/Ishara.git
   cd Ishara
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1    # PowerShell
   # or
   venv\Scripts\activate.bat      # CMD
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   ```bash
   copy .env.example .env
   ```
   Open `.env` and replace `your_gemini_api_key_here` with your actual [Google Gemini API key](https://aistudio.google.com/apikey).

5. **Run**
   ```bash
   python main.py
   ```

## Usage

- Say **"Ishara open YouTube"** → opens YouTube
- Say **"Ishara what's the time"** → tells current time
- Say **"Ishara what is machine learning"** → AI-powered answer
- Say **"Ishara exit"** → shuts down

## Project Structure

```
main.py          → Entry point, wake word loop
brain.py         → Gemini AI integration + conversation memory
commands.py      → Local command handler + AI routing
listener.py      → Speech recognition (Google STT)
voice.py         → Text-to-speech (Edge Neural TTS)
.env.example     → API key template
requirements.txt → Python dependencies
```

## Code Documentation

The codebase is well-commented with docstrings, section separators, and inline notes for better readability and understanding. This is intentional — the goal is to make the code easy to follow for anyone reading, contributing, or learning from it.

## Author

**Divyansh** – Creator of Ishara
