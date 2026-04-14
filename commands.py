"""
commands.py : Ishara Local Command Handler
Processes recognised commands and routes to the correct action.
Unknown commands fall back to the Gemini AI brain.
"""

import datetime
import webbrowser
import os

from voice import speak
from brain import ask_gemini


def handle_command(command: str) -> bool:
    """
    Match a command string to a local action or fall back to Gemini.
    Returns False to signal the main loop to exit, True to continue.
    """

    # ── Time & Date ────────────────────────────────────────────────
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")

    # ── Web ────────────────────────────────────────────────────────
    elif "open google" in command or "google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google for you")

    elif "open youtube" in command or "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube for you")

    # ── Apps ───────────────────────────────────────────────────────
    elif "calculator" in command:
        os.system("start calc")
        speak("Opening Calculator")

    elif "notepad" in command:
        os.system("start notepad")
        speak("Opening Notepad")

    elif "vs code" in command or "visual studio" in command or "vscode" in command:
        os.system("code")
        speak("Opening Visual Studio Code")

    elif "file explorer" in command or "explorer" in command:
        os.system("start explorer")
        speak("Opening File Explorer")

    elif "task manager" in command:
        os.system("start taskmgr")
        speak("Opening Task Manager")

    # ── Identity ───────────────────────────────────────────────────
    elif "who are you" in command:
        speak(
            "I am Ishara, your personal AI voice assistant, created by Divyansh. "
            "I can handle your system tasks and answer questions using Gemini AI."
        )

    elif "your name" in command:
        speak("My name is Ishara.")

    # ── Exit ───────────────────────────────────────────────────────
    elif "exit" in command or "quit" in command or "shut down" in command or "bye" in command:
        speak("Shutting down. Goodbye sir!")
        return False

    # ── AI Fallback (Gemini) ───────────────────────────────────────
    else:
        print(f"[Brain] Routing to Gemini: {command}")
        response = ask_gemini(command)
        speak(response)

    return True
