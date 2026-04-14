"""
listener.py : Ishara Speech Recognition Module
Handles microphone input and Google STT transcription.
Ambient noise calibration is done ONCE at startup (not every loop).
"""

import speech_recognition as sr

recognizer = sr.Recognizer()
_calibrated = False


def calibrate():
    """
    Calibrate for ambient noise once at startup.
    Call this before the main loop begins.
    """
    global _calibrated
    if _calibrated:
        return
    print("Calibrating microphone for ambient noise...")
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
    _calibrated = True
    print("Microphone ready.")


def listen() -> str:
    """
    Listens via microphone and returns recognised text (lowercased).
    Returns empty string on any error.
    """
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return ""
    except sr.RequestError as e:
        print(f"Speech recognition error: {e}")
        return ""
    except Exception as e:
        print(f"Listener error: {e}")
        return ""
