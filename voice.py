"""
voice.py : Ishara TTS Module
Handles text-to-speech generation and audio playback.
Falls back to console-only output if network/TTS fails after all retries.
"""

import edge_tts
import asyncio
import pygame
import uuid
import os
import time

pygame.mixer.init()

VOICE       = "en-IN-NeerjaNeural"
RATE        = "+10%"
RETRIES     = 3
RETRY_DELAY = 0.3   # seconds between retries (keep short to avoid TTS lag)


async def _generate_voice(text: str, filename: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=VOICE, rate=RATE)
    await communicate.save(filename)


def _play_audio(filename: str) -> None:
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()


def _cleanup(filename: str) -> None:
    try:
        if os.path.exists(filename):
            os.remove(filename)
    except Exception:
        pass


def speak(text: str) -> None:
    """
    Convert text to speech and play it.
    Silently retries up to RETRIES times on network errors.
    Only prints a warning if ALL retries fail (falls back to text-only mode).
    """
    print(f"Ishara: {text}")

    filename = f"voice_{uuid.uuid4()}.mp3"

    for attempt in range(1, RETRIES + 1):
        try:
            asyncio.run(_generate_voice(text, filename))
            _play_audio(filename)
            _cleanup(filename)
            return  # success

        except (TimeoutError, ConnectionError, OSError, asyncio.CancelledError):
            # Network hiccup — retry silently, no console spam
            _cleanup(filename)
            if attempt < RETRIES:
                time.sleep(RETRY_DELAY)

        except Exception as e:
            print(f"[Voice] Unexpected TTS error: {e}")
            _cleanup(filename)
            break

    # All retries exhausted
    print("[Voice] Could not reach speech servers — continuing in text-only mode.")
