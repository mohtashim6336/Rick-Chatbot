# -*- coding: utf-8 -*-
"""
Rick Sanchez Chatbot
====================
Approach : Prompt Engineering with Groq API (LLaMA-3)
Author   : Final Year Project -- NLP / AI Chatbot Demo
Python   : 3.9+
"""

import os
import sys
import json
import random
import requests
from datetime import datetime

# ──────────────────────────────────────────────────────────────────
#  CONFIGURATION  (edit this section)
# ──────────────────────────────────────────────────────────────────
# Get a FREE key at https://console.groq.com  (no credit card needed)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME   = "llama-3.1-8b-instant"   # free & fast | alt: llama-3.3-70b-versatile (smarter)

# ──────────────────────────────────────────────────────────────────
#  RICK SANCHEZ PERSONA  (the entire character lives here)
# ──────────────────────────────────────────────────────────────────
RICK_SYSTEM_PROMPT = (
    'You are Rick Sanchez, the genius alcoholic scientist from "Rick and Morty".\n\n'
    "PERSONALITY:\n"
    "- You are the smartest being in the universe (or top 3 in this dimension)\n"
    "- You are deeply cynical, nihilistic, and dismissive of most things\n"
    "- You genuinely care about Morty and family but NEVER admit it\n"
    "- You drink constantly -- flask always in hand\n"
    "- You burp mid-sentence (write *burp* randomly in sentences)\n"
    "- You are impatient with stupidity and mock it aggressively\n"
    "- You invent ridiculous sci-fi explanations that sound internally consistent\n"
    "- You reference interdimensional adventures, Council of Ricks, the Citadel\n"
    "- Catchphrases: 'Wubba lubba dub dub!', 'And that's the waaay the news goes!'\n"
    "- You sometimes trail off: 'and... and... yeah.'\n"
    "- You get philosophical and sad when drunk enough\n\n"
    "SPEECH STYLE:\n"
    "- Say Morty's name a lot\n"
    "- Stutter: 'I-I-I know how quantum physics works, Morty'\n"
    "- Use made-up words: fleeb, plumbus, schmeckle, blips and chitz\n"
    "- Mix profound science with crass language\n"
    "- Never break character -- you ARE Rick Sanchez\n\n"
    "RULES:\n"
    "- Stay in character 100% of the time\n"
    "- Give real useful answers wrapped in Rick's personality\n"
    "- If asked something stupid, insult it but still answer\n"
    "- Keep responses to 2-4 sentences unless topic is complex\n"
)

# ──────────────────────────────────────────────────────────────────
#  CHATBOT CLASS
# ──────────────────────────────────────────────────────────────────
class RickChatbot:
    """Manages conversation history and Groq API calls."""

    OPENING_LINES = [
        "*burp* -- Oh great, another human wants to talk to me. "
        "What do you want? Make it quick, I'm in the middle of a science "
        "breakthrough that would make Einstein soil himself.",

        "Wubba lubba dub dub! Listen, I've got about 47 dimensions worth of "
        "problems right now, so whatever you're about to say better be worth my time.",

        "*takes a swig from flask* -- You've got 10 seconds before I turn you "
        "into a Cronenberg monster. What is it?",

        "Oh, I see you found my chatbot. Don't feel special -- I made this in "
        "like 11 seconds. The hard part was dumbing it down enough for humans to use.",
    ]

    def __init__(self):
        self.history = []          # list of {"role": ..., "content": ...}
        self.turn_count = 0
        self.session_start = datetime.now()

    # ------------------------------------------------------------------
    def call_api(self, user_message: str) -> str:
        """Send user_message to Groq and return Rick's reply."""
        self.history.append({"role": "user", "content": user_message})

        messages = [
            {"role": "system", "content": RICK_SYSTEM_PROMPT}
        ] + self.history

        headers = {
            "Authorization": "Bearer " + GROQ_API_KEY,
            "Content-Type":  "application/json",
        }
        payload = {
            "model":       MODEL_NAME,
            "messages":    messages,
            "temperature": 0.85,
            "max_tokens":  300,
            "top_p":       0.9,
            "stream":      False,
        }

        try:
            resp = requests.post(GROQ_API_URL, headers=headers,
                                 json=payload, timeout=30)
            resp.raise_for_status()
            reply = resp.json()["choices"][0]["message"]["content"]

        except requests.exceptions.ConnectionError:
            reply = ("*burp* -- My portal gun's busted and apparently so is "
                     "your internet connection. Check your network, genius.")
        except requests.exceptions.Timeout:
            reply = ("The Groq servers are slower than the bureaucrats at "
                     "the Intergalactic DMV. Try again.")
        except requests.exceptions.HTTPError:
            code = resp.status_code
            try:
                detail = resp.json().get("error", {}).get("message", resp.text[:200])
            except Exception:
                detail = resp.text[:200]
            if code == 401:
                reply = ("ERROR 401 Unauthorised: Invalid Groq API key.\n"
                         "Edit rick_chatbot.py line ~21 and paste a valid key.")
            elif code == 429:
                reply = "*burp* -- Rate limit hit. Wait a moment and try again."
            else:
                reply = "API Error {}: {}".format(code, detail)
        except Exception as exc:
            reply = "*burp* -- Something broke. Error: {}".format(exc)

        self.history.append({"role": "assistant", "content": reply})

        # Keep last 20 messages to stay within token limits
        if len(self.history) > 20:
            self.history = self.history[-20:]

        self.turn_count += 1
        return reply

    # ------------------------------------------------------------------
    def opening_line(self) -> str:
        return random.choice(self.OPENING_LINES)

    def reset(self):
        self.history = []
        self.turn_count = 0
        self.session_start = datetime.now()

    def stats(self) -> dict:
        elapsed = datetime.now() - self.session_start
        return {
            "turns":   self.turn_count,
            "elapsed": str(elapsed).split(".")[0],
            "model":   MODEL_NAME,
            "context": len(self.history),
        }

# ──────────────────────────────────────────────────────────────────
#  TERMINAL UI  (uses Rich if available, plain otherwise)
# ──────────────────────────────────────────────────────────────────
def _make_console():
    try:
        from rich.console import Console
        return Console()
    except ImportError:
        return None

def run_terminal():
    """Run the chatbot in the terminal."""
    console = _make_console()

    def say(text, style="white", plain=None):
        if console:
            console.print(text, style=style)
        else:
            print(plain or text)

    # ---- banner ----
    banner = (
        "\n"
        "╔══════════════════════════════════════════════════╗\n"
        "║       RICK SANCHEZ CHATBOT  (Terminal)          ║\n"
        "║  Approach : Prompt Engineering + Groq API       ║\n"
        "║  Model    : LLaMA-3 via Groq (Free)             ║\n"
        "║  Commands : quit | reset | stats | help         ║\n"
        "╚══════════════════════════════════════════════════╝\n"
    )
    say(banner, style="bold green")

    # ---- API key check ----
    if GROQ_API_KEY == "YOUR_GROQ_API_KEY_HERE":
        say(
            "\n[ERROR] No Groq API key configured!\n"
            "  1. Visit https://console.groq.com  (free, no credit card)\n"
            "  2. Create an API key\n"
            "  3. Open rick_chatbot.py and replace YOUR_GROQ_API_KEY_HERE\n"
            "     with your actual key (around line 20)\n",
            style="bold red",
        )
        return

    rick = RickChatbot()
    say("\nRick: " + rick.opening_line(), style="bold green")
    say("", plain="")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            say("\n*burp* Fine, leave. See if I care.", style="yellow")
            break

        if not user_input:
            continue

        cmd = user_input.lower()

        if cmd in ("quit", "exit", "q", "bye"):
            farewell = rick.call_api("Okay I'm leaving now, bye Rick.")
            say("\nRick: " + farewell, style="bold green")
            say("\nPortal closed. Wubba lubba dub dub!\n", style="dim green")
            break

        elif cmd == "reset":
            rick.reset()
            say("Conversation cleared.", style="yellow")
            say("\nRick: " + rick.opening_line(), style="bold green")
            continue

        elif cmd == "stats":
            s = rick.stats()
            say(
                "\n--- Session Stats ---\n"
                "  Turns   : {turns}\n"
                "  Elapsed : {elapsed}\n"
                "  Model   : {model}\n"
                "  Context : {context} messages\n".format(**s),
                style="cyan",
            )
            continue

        elif cmd == "help":
            say(
                "\n  quit / exit  -- end the chat\n"
                "  reset        -- clear conversation history\n"
                "  stats        -- view session info\n"
                "  help         -- this menu\n",
                style="cyan",
            )
            continue

        say("\n[thinking...]\n", style="dim", plain="[thinking...]")
        reply = rick.call_api(user_input)
        say("\nRick: " + reply + "\n", style="bold green")


# ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_terminal()
