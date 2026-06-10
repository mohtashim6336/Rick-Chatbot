# -*- coding: utf-8 -*-
"""
Rick Sanchez Chatbot -- Desktop GUI
====================================
Approach : Prompt Engineering + Groq API
Library  : FreeSimpleGUI (already installed in gemini venv)
Python   : 3.9+
"""

import os
import sys
import threading
import random

# ── FreeSimpleGUI ─────────────────────────────────────────────────
try:
    import FreeSimpleGUI as sg
except ImportError:
    print("ERROR: FreeSimpleGUI not found.")
    print("Run: pip install FreeSimpleGUI")
    sys.exit(1)

# ── Core chatbot (same folder) ────────────────────────────────────
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

from rick_chatbot import RickChatbot, GROQ_API_KEY, MODEL_NAME

# ──────────────────────────────────────────────────────────────────
#  THEME / COLOURS
# ──────────────────────────────────────────────────────────────────
BG        = "#0a0e1a"   # deep space
PANEL     = "#111827"   # sidebar
INPUT_BG  = "#1a2234"   # input box
GREEN     = "#39ff14"   # portal green (neon)
YELLOW    = "#fbbf24"   # Morty yellow
GREY      = "#9ca3af"   # dim text
WHITE     = "#f0f4f8"   # primary text
RED       = "#ef4444"   # error
AMBER     = "#f59e0b"   # warning

FONT      = ("Consolas", 11)
FONT_SM   = ("Consolas",  9)
FONT_LG   = ("Consolas", 14, "bold")
FONT_BOLD = ("Consolas", 11, "bold")

RICK_FACTS = [
    "Rick has an IQ of 312. Or at least that's what he claims.",
    "Rick's portal gun uses concentrated dark matter as fuel.",
    "Rick once turned himself into a pickle to avoid family therapy.",
    "Rick invented interdimensional cable in his garage.",
    "Rick's real name is Richard Daniel Sanchez.",
    "Mega-seeds from Dimension C-137 can boost IQ temporarily.",
    "Blips and Chitz is Rick's favourite interdimensional arcade.",
    "*burp* -- Infinity exists. So does infinite stupidity.",
]

# ──────────────────────────────────────────────────────────────────
#  LAYOUT
# ──────────────────────────────────────────────────────────────────
def build_layout():
    sg.theme("DarkBlack")

    # ---- title row ----
    title_row = [
        sg.Text("RICK SANCHEZ CHATBOT", font=FONT_LG,
                background_color=BG, text_color=GREEN, pad=(10, 8)),
        sg.Push(background_color=BG),
        sg.Text("Prompt Engineering | LLaMA-3 via Groq (Free)",
                font=FONT_SM, background_color=BG, text_color=GREY, pad=(10, 8)),
    ]

    # ---- chat display ----
    chat_area = [
        sg.Multiline(
            default_text=(
                "=== RICK SANCHEZ CHATBOT ===\n"
                "Approach : Prompt Engineering (No Fine-Tuning)\n"
                "Model    : {}\n"
                "Commands : reset | stats | help\n"
                "==========================================\n\n"
                "[Rick] *burp* -- Oh look, someone figured out how\n"
                "       to run a chatbot. Ask me something, genius.\n\n"
            ).format(MODEL_NAME),
            size=(75, 22),
            key="-CHAT-",
            background_color=BG,
            text_color=WHITE,
            font=FONT,
            autoscroll=True,
            disabled=True,
            expand_x=True,
            expand_y=True,
        )
    ]

    # ---- input row ----
    input_row = [
        sg.Text("You:", font=FONT_BOLD, background_color=BG,
                text_color=YELLOW, pad=(8, 5)),
        sg.Input(
            key="-INPUT-",
            font=FONT,
            background_color=INPUT_BG,
            text_color=WHITE,
            expand_x=True,
            pad=(4, 5),
        ),
        sg.Button("Send  [Enter]", key="-SEND-", font=FONT_BOLD,
                  button_color=(BG, GREEN), bind_return_key=True, pad=(6, 5)),
    ]

    # ---- button row ----
    btn_row = [
        sg.Button("Reset",    key="-RESET-", font=FONT_SM,
                  button_color=(WHITE, PANEL), pad=(4, 3)),
        sg.Button("Stats",    key="-STATS-", font=FONT_SM,
                  button_color=(WHITE, PANEL), pad=(4, 3)),
        sg.Button("Fact",     key="-FACT-",  font=FONT_SM,
                  button_color=(YELLOW, PANEL), pad=(4, 3)),
        sg.Push(background_color=BG),
        sg.Text("*", key="-DOT-", font=("Consolas", 14),
                text_color=GREEN, background_color=BG),
        sg.Text("Ready", key="-STATUS-", font=FONT_SM,
                text_color=GREY, background_color=BG, size=(28, 1)),
        sg.Button("Exit", key="-EXIT-", font=FONT_SM,
                  button_color=(WHITE, RED), pad=(4, 3)),
    ]

    # ---- sidebar ----
    sidebar = [
        [sg.Text("ABOUT", font=("Consolas", 9, "bold"),
                 background_color=PANEL, text_color=GREEN, pad=(6, 6))],
        [sg.HorizontalSeparator()],
        [sg.Text(
            "Technique:\n"
            "Prompt Engineering\n\n"
            "Why not Fine-Tuning?\n"
            " No GPU needed\n"
            " No dataset prep\n"
            " Instant results\n"
            " Highly flexible\n\n"
            "Model: LLaMA-3 8B\n"
            "Provider: Groq (Free)\n\n"
            "NLP Concepts:\n"
            " System Prompts\n"
            " Persona Design\n"
            " Context Windows\n"
            " Temperature Ctrl\n"
            " Turn History\n\n"
            "Libraries:\n"
            " requests\n"
            " FreeSimpleGUI\n"
            " rich (terminal)\n\n"
            "Wubba lubba\ndub dub!",
            font=("Consolas", 8),
            background_color=PANEL,
            text_color=GREY,
            pad=(8, 4),
        )],
    ]

    # ---- fact bar ----
    fact_bar = [
        sg.Text(
            random.choice(RICK_FACTS),
            key="-FACT_BAR-",
            font=("Consolas", 8),
            background_color=BG,
            text_color=GREY,
            pad=(8, 3),
        )
    ]

    layout = [
        [sg.Column([title_row], background_color=BG, expand_x=True, pad=(0,0))],
        [sg.HorizontalSeparator(color=GREEN)],
        [
            sg.Column(
                [chat_area, input_row, btn_row],
                background_color=BG,
                expand_x=True, expand_y=True,
                pad=(5, 5),
            ),
            sg.Column(
                sidebar,
                background_color=PANEL,
                vertical_alignment="top",
                size=(180, 600),
                pad=(5, 5),
            ),
        ],
        [sg.HorizontalSeparator()],
        fact_bar,
    ]
    return layout


# ──────────────────────────────────────────────────────────────────
#  GUI APP CLASS
# ──────────────────────────────────────────────────────────────────
class RickGUI:
    def __init__(self):
        self.rick = RickChatbot()
        self.busy = False

    # ---- helpers ----
    def _chat_write(self, window, tag: str, text: str):
        """Append a coloured line to the chat area."""
        window["-CHAT-"].update(disabled=False)
        if tag == "rick":
            window["-CHAT-"].print("[Rick] " + text + "\n",
                                   text_color=GREEN)
        elif tag == "user":
            window["-CHAT-"].print("[You]  " + text,
                                   text_color=YELLOW)
        elif tag == "sys":
            window["-CHAT-"].print("--- " + text + " ---\n",
                                   text_color=GREY)
        window["-CHAT-"].update(disabled=True)

    def _set_status(self, window, text: str, dot_color: str = GREEN):
        window["-STATUS-"].update(text)
        window["-DOT-"].update(text_color=dot_color)

    # ---- background thread ----
    def _ask_thread(self, window, user_input: str):
        try:
            reply = self.rick.call_api(user_input)
        except Exception as exc:
            reply = "Error: {}".format(exc)
        window.write_event_value("-REPLY-", reply)

    # ---- main loop ----
    def run(self):
        layout = build_layout()
        window = sg.Window(
            "Rick Sanchez Chatbot -- Prompt Engineering Demo",
            layout,
            background_color=BG,
            resizable=True,
            size=(1050, 720),
            finalize=True,
        )
        window["-INPUT-"].bind("<Return>", "-SEND-")

        while True:
            event, values = window.read(timeout=200)

            if event in (sg.WIN_CLOSED, "-EXIT-"):
                break

            # ---- send ----
            elif event in ("-SEND-", "-INPUT--SEND-") and not self.busy:
                text = values["-INPUT-"].strip()
                if not text:
                    continue
                window["-INPUT-"].update("")
                self._chat_write(window, "user", text)
                self.busy = True
                self._set_status(window, "Rick is thinking...", AMBER)
                window["-SEND-"].update(disabled=True)
                threading.Thread(
                    target=self._ask_thread,
                    args=(window, text),
                    daemon=True,
                ).start()

            # ---- reply arrives ----
            elif event == "-REPLY-":
                self._chat_write(window, "rick", values["-REPLY-"])
                self.busy = False
                self._set_status(window, random.choice(
                    ["Ready", "Wubba lubba!", "*burp*", "Science rules."]))
                window["-SEND-"].update(disabled=False)
                window["-INPUT-"].set_focus()

            # ---- reset ----
            elif event == "-RESET-":
                self.rick.reset()
                window["-CHAT-"].update(disabled=False)
                window["-CHAT-"].update("")
                window["-CHAT-"].update(disabled=True)
                self._chat_write(window, "sys", "Chat cleared")
                self._chat_write(window, "rick", self.rick.opening_line())

            # ---- stats ----
            elif event == "-STATS-":
                s = self.rick.stats()
                sg.popup_no_wait(
                    "Session Statistics\n\n"
                    "Turns   : {turns}\n"
                    "Time    : {elapsed}\n"
                    "Model   : {model}\n"
                    "Context : {context} messages\n\n"
                    "Wubba lubba dub dub!".format(**s),
                    title="Stats",
                    background_color=PANEL,
                    text_color=GREEN,
                    font=FONT,
                )

            # ---- fact ----
            elif event == "-FACT-":
                fact = random.choice(RICK_FACTS)
                window["-FACT_BAR-"].update(fact)
                self._chat_write(window, "sys", fact)

        window.close()


# ──────────────────────────────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────────────────────────────
def main():
    if GROQ_API_KEY == "YOUR_GROQ_API_KEY_HERE":
        sg.theme("DarkBlack")
        sg.popup_error(
            "No Groq API Key configured!\n\n"
            "Steps:\n"
            "1. Go to https://console.groq.com\n"
            "2. Sign up (free, no credit card)\n"
            "3. Create an API Key\n"
            "4. Open rick_chatbot.py  (line ~20)\n"
            "   Replace  YOUR_GROQ_API_KEY_HERE\n"
            "   with your actual key\n\n"
            "Then run this file again.",
            title="API Key Required",
            font=FONT,
        )
        return
    RickGUI().run()


if __name__ == "__main__":
    main()
