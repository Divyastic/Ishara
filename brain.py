"""
brain.py : Ishara AI Brain Module
Handles Gemini API integration for intelligent responses.
Features:
  - Model fallback chain (4 models) with retry on 429 / 503
  - Short-term conversation memory (last 10 messages)
  - Hinglish / Hindi language support
"""

from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv(override=True)  # .env values override any stale system environment variables

# ──────────────────────────────────────────────
#  🔑 API KEY — loaded from environment / .env file
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise EnvironmentError(
        "GEMINI_API_KEY is not set. "
        "Add it to your .env file or set it as a system environment variable."
    )
# ──────────────────────────────────────────────

# Models tried in order of preference (lowest cost/quota pressure first)
MODEL_CHAIN = [
    "gemini-2.5-flash-lite",
    "gemini-2.0-flash",
    "gemini-2.5-flash",
    "gemini-flash-latest",
]

# Errors that mean "try the next model"
RETRYABLE = ("429", "503", "RESOURCE_EXHAUSTED", "UNAVAILABLE")

# System prompt — voice-optimised, brevity-first
SYSTEM_PROMPT = (
    "You are Ishara, a smart and friendly female AI voice assistant created by Divyansh, running on Windows. "
    "IMPORTANT RULES: "
    "1. Always reply in the SAME language the user speaks. If they speak Hindi or Hinglish, reply in Hinglish (mix of Hindi and English words written in English script). If they speak English, reply in English. "
    "2. Always answer in 1-2 complete sentences. Never cut off mid-sentence. "
    "3. Never use markdown, bullet points, numbered lists, emojis, or any special formatting — plain spoken language only. "
    "4. Be direct and natural, like a conversation. Get to the point immediately."
)

_client = None

# ── Conversation memory ───────────────────────────────────────────────────────
# Stores the last MAX_HISTORY messages as types.Content SDK objects.
MAX_HISTORY = 10
history: list[types.Content] = []


def _get_client():
    global _client
    if _client is None:
        _client = genai.Client(api_key=API_KEY)
    return _client


def ask_gemini(prompt: str) -> str:
    """
    Send a prompt to Gemini with full conversation history.
    - Appends user turn to history before sending.
    - Appends model reply to history on success.
    - Trims history to last MAX_HISTORY messages to control token usage.
    - Retries next model on 429 (quota) or 503 (overload) errors.
    """
    global history

    # Build user turn as SDK Content object and add to history
    user_turn = types.Content(
        role="user",
        parts=[types.Part(text=prompt)]
    )
    history.append(user_turn)
    if len(history) > MAX_HISTORY:
        history = history[-MAX_HISTORY:]

    client = _get_client()

    for model in MODEL_CHAIN:
        try:
            response = client.models.generate_content(
                model=model,
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    max_output_tokens=300,  # raised to prevent mid-sentence cutoff in Hindi/Hinglish
                ),
            )
            # Safety guard: response.text can be None/raise if Gemini blocks the response
            reply = (response.text or "").strip()
            if not reply:
                reply = "Mujhe samajh nahi aaya, please rephrase karo."
            print(f"[Brain] Responded via: {model}")

            # Store model reply as SDK Content object
            model_turn = types.Content(
                role="model",
                parts=[types.Part(text=reply)]
            )
            history.append(model_turn)
            if len(history) > MAX_HISTORY:
                history = history[-MAX_HISTORY:]

            return reply

        except Exception as e:
            err = str(e)
            if any(code in err for code in RETRYABLE):
                print(f"[Brain] {model} unavailable ({err[:60].strip()}) — trying next...")
                continue  # no sleep — move to next model immediately for fastest response
            else:
                print(f"[Brain] Fatal error on {model}: {e}")
                # Remove the user turn we added — don't poison history with a failed exchange
                history.pop()
                return "I encountered an error while thinking. Please try again."

    # All models failed — remove the user turn from history
    history.pop()
    return "All AI models are currently busy. Please try again in a minute."
