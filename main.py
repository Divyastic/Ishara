"""
main.py : Ishara Entry Point (v2.0)
Modular AI Voice Assistant with Gemini integration.

Run: python main.py
"""

from voice import speak
from listener import listen, calibrate
from commands import handle_command

WAKE_WORD = "ishara"


def main():
    speak("Ishara is online sir. How can I help you?")
    calibrate()  # one-time mic calibration — no more 0.5s delay per listen loop

    running = True
    while running:
        try:
            raw = listen()

            if not raw:
                continue  # Nothing heard, keep listening

            if WAKE_WORD in raw:
                speak("Sure sir!")
                # Strip wake word and any surrounding space
                command = raw.replace(WAKE_WORD, "").strip()

                if command:
                    running = handle_command(command)
                # If only the wake word was said (no command), loop back to listen

        except KeyboardInterrupt:
            speak("Goodbye sir!")
            break
        except Exception as e:
            print(f"[Main] Unexpected error: {e}")
            speak("Something went wrong. I'm still listening.")


if __name__ == "__main__":
    main()
