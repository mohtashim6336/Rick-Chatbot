# Rick Sanchez Chatbot — Complete Project Documentation

> **Project Type:** Natural Language Processing (NLP) — Conversational AI
> **Approach:** Prompt Engineering with a Large Language Model (LLM) API
> **Language:** Python 3.9
> **Author:** Final Year Project — AI / NLP Chatbot Demo

---

## Table of Contents

1. [Background — What is Rick and Morty?](#1-background)
2. [What is This Project?](#2-what-is-this-project)
3. [Project Goal and Motivation](#3-project-goal-and-motivation)
4. [Tech Stack](#4-tech-stack)
5. [Architecture — How It Works](#5-architecture)
6. [The Old Approach — DialoGPT Fine-Tuning](#6-the-old-approach)
7. [The New Approach — Prompt Engineering](#7-the-new-approach)
8. [What Data Does It Use?](#8-what-data-does-it-use)
9. [Key NLP Concepts Demonstrated](#9-key-nlp-concepts)
10. [How the Chatbot Responds — Step by Step](#10-step-by-step-response)
11. [File Structure](#11-file-structure)
12. [How to Run](#12-how-to-run)
13. [Example Conversations](#13-example-conversations)
14. [Limitations](#14-limitations)
15. [Future Extensions](#15-future-extensions)
16. [Glossary](#16-glossary)

---

## 1. Background

### What is Rick and Morty?

**Rick and Morty** is an American adult animated science fiction sitcom created by **Justin Roiland** and **Dan Harmon**. It premiered on Cartoon Network's Adult Swim block in December 2013 and quickly became one of the most popular and critically acclaimed animated series in the world.

The show follows **Rick Sanchez**, a brilliantly cynical, alcoholic scientist, and his nervous teenage grandson **Morty Smith** as they travel across infinite parallel dimensions, alternate universes, and alien civilisations — all while dealing with ordinary suburban family life.

### The Main Characters

| Character | Description |
|---|---|
| **Rick Sanchez** | A genius but deeply flawed, nihilistic, alcoholic scientist. Considered one of the smartest beings in the universe. Travels across dimensions with his portal gun. Secretly emotional about his family. |
| **Morty Smith** | Rick's 14-year-old grandson — naive, anxious, and frequently dragged into dangerous interdimensional adventures. Acts as Rick's moral compass. |
| **Beth Smith** | Rick's daughter and Morty's mother. A horse heart surgeon who worships her absent father. |
| **Jerry Smith** | Morty's father. Widely considered the least intelligent character. Rick barely tolerates his existence. |

### Rick's Distinctive Personality

Rick Sanchez has one of the most **distinctive, quotable, and analysable** personalities in pop culture:

- He talks about real scientific concepts (quantum physics, dark matter, string theory) mixed with fictional sci-fi inventions
- He has a unique speech pattern — burping mid-sentence, stuttering, using made-up words like "fleeb", "plumbus", "schmeckle"
- He uses catchphrases: *"Wubba lubba dub dub!"*, *"And that's the waaay the news goes!"*
- He is deeply cynical and nihilistic on the surface but secretly emotional and caring
- He is often drunk and makes references to interdimensional councils, alien bureaucracies, and parallel universe politics

### Why Rick as a Chatbot Character?

Rick is perfect for an NLP persona project because:
1. His vocabulary and speech style are **highly distinctive** — easy to evaluate whether the AI sounds like him
2. He discusses **real science** — the AI must demonstrate knowledge, not just imitate style
3. His personality has **emotional depth** — the AI must handle both sarcasm and rare moments of sincerity
4. He is a **well-documented fictional character** — the LLM already has extensive knowledge of him from its training data

---

## 2. What is This Project?

This project is a **conversational AI chatbot** that simulates talking to **Rick Sanchez** — the fictional scientist from Rick and Morty.

When you type any message, the chatbot generates a completely **original reply in Rick's voice** — with his sarcasm, his intelligence, his catchphrases, his burping, and his unique cynical worldview.

### What This Project is NOT

- **Not** a rule-based chatbot (no hardcoded if/else replies or decision trees)
- **Not** a search engine that retrieves Rick quotes from a database
- **Not** a simple keyword matcher
- **Not** a pre-recorded script player

### What This Project IS

- A **generative AI chatbot** that creates brand-new, original replies every time
- Powered by a **Large Language Model** that understands conversational context
- The LLM is "shaped" to behave like Rick using a carefully designed **system prompt**
- It maintains **multi-turn conversation memory** — Rick remembers what was discussed earlier in the session

---

## 3. Project Goal and Motivation

### Academic Goal

To demonstrate and compare two approaches to building a character-based NLP chatbot:

| Approach | Method | Era |
|---|---|---|
| **Old Way** | Fine-tune DialoGPT on Rick's dialogue dataset | Pre-2022 |
| **New Way** | Prompt Engineer a modern LLM (LLaMA 3.1) | 2023–Present |

The project shows that modern prompt engineering **outperforms** fine-tuning for this task — in quality, speed, and cost.

### Practical Goal

To build a working, interactive chatbot that:
1. Responds convincingly in Rick's voice
2. Handles any topic the user raises
3. Remembers conversation context across multiple turns
4. Runs with **zero GPU, zero training time, zero cost**
5. Has both a terminal UI and a desktop GUI

### The Key Research Question

> *"Can prompt engineering with a modern pre-trained LLM replace the need for fine-tuning a smaller domain-specific model on character dialogue data?"*

**Conclusion:** Yes — and it produces significantly better, more creative, and more consistent results.

---

## 4. Tech Stack

### Complete Technology List

| Component | Technology | Version | Purpose |
|---|---|---|---|
| Programming Language | Python | 3.9 | All application logic |
| AI Model | LLaMA 3.1 8B Instant | Meta AI | Text generation (the "brain") |
| LLM Provider | Groq API | Cloud | Hosts and runs the AI model, provides fast inference |
| HTTP Client | `requests` | 2.32+ | Makes API calls from Python to Groq |
| Terminal UI | `rich` | 14.0+ | Coloured, formatted output in the terminal |
| Desktop GUI | `FreeSimpleGUI` | 5.1+ | Desktop window with chat interface |
| Data Format | JSON | — | API request and response format |
| Virtual Environment | Python 3.9 venv | — | Isolated package management (gemini venv) |

### Why Each Technology Was Chosen

**Groq API (instead of OpenAI / Anthropic Claude)**
- 100% **free tier** with no credit card required
- **No billing** — generous rate limits on free plan
- Extremely **fast inference** (~500 tokens/second) — responses feel instant
- Uses the **same API format as OpenAI** — code is portable to other providers

**LLaMA 3.1 8B Instant (instead of GPT-4 or Claude)**
- **Open-source** model released by Meta (Facebook AI Research) under a permissive licence
- "8B" = 8 billion parameters — powerful mid-sized model
- "Instant" variant is optimised for low latency
- **Free** on Groq's platform
- Highly capable at understanding and following persona instructions in system prompts

**FreeSimpleGUI (instead of PyQt or Tkinter directly)**
- Already **installed** in the project's gemini virtual environment
- Simple Python GUI toolkit built on top of tkinter
- Requires **no extra dependencies** beyond Python's standard library
- Produces clean, functional desktop windows with minimal code

**requests library (instead of httpx or aiohttp)**
- Already **installed** in the virtual environment
- Standard, well-documented HTTP library for Python
- Simple synchronous API — easy to understand and debug

---

## 5. Architecture

### High-Level System Diagram

```
+----------------------------------------------------------+
|                        USER                              |
|         Types: "What do you think about AI?"             |
+-------------------------+--------------------------------+
                          |
                          v
+----------------------------------------------------------+
|                  PYTHON APPLICATION                      |
|                                                          |
|  1. Receive user input string                            |
|  2. Append to conversation_history list                  |
|  3. Build JSON payload:                                  |
|       - messages[0] = System Prompt (Rick's persona)     |
|       - messages[1..n] = Conversation history            |
|       - messages[last] = New user message                |
|  4. Send HTTP POST request to Groq API                   |
+-------------------------+--------------------------------+
                          |  HTTP POST (JSON over HTTPS)
                          v
+----------------------------------------------------------+
|               GROQ API  (api.groq.com)                   |
|          Endpoint: /openai/v1/chat/completions           |
|          Authentication: Bearer token (API key)          |
+-------------------------+--------------------------------+
                          |  Routes request to model
                          v
+----------------------------------------------------------+
|         LLAMA 3.1 8B INSTANT  (on Groq servers)          |
|                                                          |
|  Input:  [System: Be Rick Sanchez] +                     |
|          [Conversation history] +                        |
|          [User: "What do you think about AI?"]           |
|                                                          |
|  Process: Generates text token by token based on         |
|           probability distributions from its training    |
|                                                          |
|  Output: "*burp* AI? That's cute..."                     |
+-------------------------+--------------------------------+
                          |  JSON response
                          v
+----------------------------------------------------------+
|                  PYTHON APPLICATION                      |
|                                                          |
|  1. Parse JSON: extract choices[0].message.content       |
|  2. Append Rick's reply to conversation_history          |
|  3. Trim history to last 20 messages if needed           |
|  4. Display reply to user (terminal or GUI)              |
+-------------------------+--------------------------------+
                          |
                          v
+----------------------------------------------------------+
|                     USER SEES                            |
|   "*burp* AI? That's cute. Real intelligence doesn't     |
|    need gradient descent to figure out Morty is dumb."   |
+----------------------------------------------------------+
```

---

## 6. The Old Approach

### DialoGPT Fine-Tuning (Documented in dialogpt_reference.py)

**DialoGPT** is a conversational language model released by Microsoft in 2019. It was trained on 147 million Reddit conversation threads to generate natural dialogue responses.

### What Fine-Tuning Means

Fine-tuning means taking a model that is already trained on general data and continuing to train it on a **specific, smaller dataset** so it learns to behave in a particular way.

For this chatbot, the idea was:
1. Collect all of Rick Sanchez's dialogue lines from Rick and Morty scripts
2. Train DialoGPT further on those lines
3. The model "learns" Rick's speech patterns from the data

### The Fine-Tuning Pipeline

```
Rick & Morty Script CSV
        |
        v  (filter by character == "Rick")
Rick's Dialogue Lines
        |
        v  (create input-response pairs)
Training Pairs [(context, response), ...]
        |
        v  (tokenize with DialoGPT tokenizer)
Numerical Tensors [token_ids, attention_masks]
        |
        v  (run Trainer for 3 epochs on GPU)
Fine-Tuned DialoGPT Model (~350MB saved file)
        |
        v  (load model and generate)
Rick's Responses (often repetitive)
```

### Why This Approach Has Problems

| Problem | Detail |
|---|---|
| Requires GPU | Training for 3 epochs takes 2–4 hours on a GPU, 20+ hours on CPU |
| Requires Dataset | Must find, download, and preprocess a Rick & Morty script CSV |
| Expensive | Google Colab Pro or cloud GPU costs money |
| Heavy Dependencies | `torch` + `transformers` = 4GB+ of libraries to install |
| Poor Output Quality | DialoGPT (345M params) is much weaker than LLaMA 3.1 (8B params) |
| Inflexible | Changing the persona requires full retraining |
| Storage | Saved model is 350MB+ per character |

---

## 7. The New Approach

### Prompt Engineering (Used in rick_chatbot.py)

**Prompt Engineering** is the practice of designing the *instructions* and *context* given to a pre-trained LLM to shape its behaviour — **without any retraining whatsoever**.

The model is already trained. We just tell it what role to play.

### The System Prompt

The entire Rick Sanchez persona is encoded in a single text block:

```
You are Rick Sanchez, the genius alcoholic scientist from "Rick and Morty".

PERSONALITY:
- You are the smartest being in the universe (top 3 in this dimension)
- You are deeply cynical, nihilistic, and dismissive of most things
- You genuinely care about Morty and family but NEVER admit it
- You drink constantly -- flask always in hand
- You burp mid-sentence (write *burp* randomly in sentences)
- You invent ridiculous sci-fi explanations that are internally consistent
- You reference: Council of Ricks, the Citadel, interdimensional adventures
- Catchphrases: "Wubba lubba dub dub!", "And that's the waaay the news goes!"

SPEECH STYLE:
- Say Morty's name frequently
- Stutter: "I-I-I know how quantum physics works, Morty"
- Use made-up words: fleeb, plumbus, schmeckle, blips and chitz

RULES:
- Stay in character 100% of the time
- Give real useful answers wrapped in Rick's personality
- Keep responses 2-4 sentences unless topic is complex
```

This single text block transforms LLaMA 3.1's responses from generic AI replies into Rick's voice.

### Why This Works

Modern LLMs like LLaMA 3.1 are trained on **trillions of words** from across the internet — including:
- Rick and Morty episode transcripts and fan wikis
- Character analyses and pop culture discussions
- TV databases and script sites

The model **already knows** who Rick Sanchez is, how he speaks, and what he believes. The system prompt simply **activates and focuses** that existing knowledge.

---

## 8. What Data Does It Use?

### Zero Training Data

This project uses **no training dataset at all**. There is no CSV file of Rick's dialogues. There is no preprocessing pipeline. There is no data loading step.

### Pre-training Data (Inside the Model)

The LLaMA 3.1 8B model was trained by Meta on approximately **15 trillion tokens** of text data including:
- CommonCrawl web pages (massive internet crawl)
- Wikipedia (all languages)
- Books and literature
- Code repositories (GitHub)
- News articles
- Academic papers
- **Fan sites, wikis, and TV databases** — which include Rick and Morty content

This pre-training is why the model "knows" Rick Sanchez without us providing any data.

### Runtime Data (Per Conversation)

The only data used at runtime is what the user types. No files are read. No databases are queried.

Each API call sends this JSON structure in memory:

```json
{
  "model": "llama-3.1-8b-instant",
  "messages": [
    {
      "role": "system",
      "content": "You are Rick Sanchez... [~500 word persona description]"
    },
    {
      "role": "user",
      "content": "Hello Rick"
    },
    {
      "role": "assistant",
      "content": "*burp* -- What do you want?"
    },
    {
      "role": "user",
      "content": "What do you think about Morty?"
    }
  ],
  "temperature": 0.85,
  "max_tokens": 300,
  "top_p": 0.9
}
```

### Conversation History Management

```python
# After each exchange:
self.history.append({"role": "user", "content": user_input})
self.history.append({"role": "assistant", "content": reply})

# Keep only the last 20 messages to avoid hitting token limits
if len(self.history) > 20:
    self.history = self.history[-20:]
```

This gives the chatbot a rolling memory of the last ~10 conversation turns.

---

## 9. Key NLP Concepts

### 1. System Prompts / Persona Conditioning

A **system prompt** is a special instruction sent to the LLM before the conversation begins. It sets the AI's role, constraints, and personality for the entire session. This is the core technique that makes Rick's persona work.

Without system prompt → generic LLM response  
With system prompt → Rick Sanchez response

### 2. Temperature

**Temperature** is a floating point number that controls how "random" or "creative" the model's output is.

| Temperature | Behaviour | Best For |
|---|---|---|
| 0.0 | Always picks the most likely word | Facts, code generation |
| 0.3 | Slightly varied, mostly predictable | Formal writing |
| 0.7 | Balanced creativity | General chat |
| **0.85** | **Creative and varied** | **Rick's chaotic personality (our setting)** |
| 1.2+ | Very random, sometimes incoherent | Creative writing experiments |

### 3. Context Window

The context window is the maximum number of **tokens** the LLM can consider at once. LLaMA 3.1 8B has an 8,192 token context window (~6,000 words).

We manage this by keeping only the last 20 messages in history, preventing the context from overflowing.

### 4. Top-P Sampling (Nucleus Sampling)

`top_p = 0.9` means the model only considers the smallest set of tokens whose cumulative probability adds up to 90%. This filters out very unlikely words while still allowing creative variety.

### 5. Role-Based Messages

The OpenAI-compatible API uses three message roles:
- `system` — instructions and persona (sent at start, invisible to user)
- `user` — human's messages
- `assistant` — the model's previous replies

This structure gives the model full context of who said what and in what order.

### 6. Persona Transfer (Zero-Shot Character Simulation)

The model was never explicitly trained on Rick's dialogue — yet it produces convincing Rick responses. This is **zero-shot persona transfer**: giving the model a character description and having it immediately embody that character without any examples.

### 7. Max Tokens

`max_tokens = 300` caps Rick's response at approximately 200-300 words. This keeps responses concise and in character (Rick doesn't give long lectures unless the topic is "worth his time").

---

## 10. Step by Step Response

### What Happens When You Type "What is dark matter?"

**Step 1 — Input captured**
```python
user_input = "What is dark matter?"
```

**Step 2 — Added to history list**
```python
self.history.append({"role": "user", "content": "What is dark matter?"})
```

**Step 3 — Full messages list assembled**
```python
messages = [
    {"role": "system",    "content": "You are Rick Sanchez..."},  # always first
    {"role": "user",      "content": "Hello Rick"},               # prev turn
    {"role": "assistant", "content": "*burp* What do you want?"}, # prev reply
    {"role": "user",      "content": "What is dark matter?"}      # new message
]
```

**Step 4 — HTTP request sent to Groq**
```
POST https://api.groq.com/openai/v1/chat/completions
Authorization: Bearer gsk_xxxxx
Content-Type: application/json

{messages, model, temperature: 0.85, max_tokens: 300}
```

**Step 5 — LLaMA 3.1 processes on Groq servers**

The model reads the full context from beginning to end and generates the reply word-by-word (token-by-token), each word chosen based on probability distributions learned during pre-training.

**Step 6 — Response received (~1 second)**
```json
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "*burp* -- Dark matter, Morty! It's the invisible scaffolding..."
    }
  }]
}
```

**Step 7 — Text extracted from JSON**
```python
reply = response.json()["choices"][0]["message"]["content"]
```

**Step 8 — Stored in history and displayed**
```python
self.history.append({"role": "assistant", "content": reply})
# Display in terminal with green colour using rich
# or in GUI chat window
```

---

## 11. File Structure

```
uni chatbot/
|
+-- rick_chatbot.py         Main chatbot: API logic + terminal UI
|    |
|    +-- GROQ_API_KEY        API key (line 21)
|    +-- MODEL_NAME          AI model name (line 23)
|    +-- RICK_SYSTEM_PROMPT  Full Rick persona (lines 28-75)
|    +-- class RickChatbot   Core chatbot class
|    |    +-- call_api()     Sends message, gets reply from Groq
|    |    +-- opening_line() Returns a random Rick greeting
|    |    +-- reset()        Clears conversation history
|    |    +-- stats()        Returns session statistics
|    +-- _make_console()     Creates Rich console (lazy, only if needed)
|    +-- run_terminal()      Interactive terminal chat loop
|
+-- rick_gui.py             Desktop GUI application
|    |
|    +-- COLORS             Rick & Morty dark colour scheme dict
|    +-- RICK_FACTS         Random fact strings for status bar
|    +-- build_layout()     Constructs FreeSimpleGUI window layout
|    +-- class RickGUI       Main GUI app class
|         +-- _chat_write() Appends coloured text to chat box
|         +-- _set_status() Updates status bar text/dot
|         +-- _ask_thread() Background thread: calls API without freezing UI
|         +-- run()         Main window event loop
|         +-- main()        Entry point: checks API key, launches GUI
|
+-- setup.py                Interactive API key and model configuration
|
+-- dialogpt_reference.py   Old DialoGPT fine-tuning code (reference only)
|
+-- requirements.txt        Python package dependencies
|
+-- run_terminal.bat        Windows launcher for terminal version
+-- run_gui.bat             Windows launcher for GUI version
+-- DOCUMENTATION.md        This file
```

---

## 12. How to Run

### Requirements

- Python 3.9 (already installed)
- Packages: `requests`, `rich`, `FreeSimpleGUI` (all in gemini venv)
- Free Groq API key

### Getting a Free API Key

1. Go to **[https://console.groq.com](https://console.groq.com)**
2. Click **Sign Up** — no credit card needed
3. Go to **API Keys** in the left menu
4. Click **Create API Key**
5. Copy the key (format: `gsk_...`)

### Setting Your Key

Open `rick_chatbot.py` and find line 21:
```python
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "PASTE_YOUR_KEY_HERE")
```

### Running the Chatbot

**Option A — Terminal (from VS Code or any CMD):**
```
cd "d:\VSCODE\FINAL YEAR PROJECT\desktop apps\uni chatbot"
python rick_chatbot.py
```

**Option B — Desktop GUI:**
```
python rick_gui.py
```

**Option C — Double-click in File Explorer:**
- `run_terminal.bat` for terminal version
- `run_gui.bat` for GUI version

### Available Models (all free on Groq)

| Model ID | Speed | Quality |
|---|---|---|
| `llama-3.1-8b-instant` | Very fast | Good (default) |
| `llama-3.3-70b-versatile` | Slower | Best |
| `gemma2-9b-it` | Fast | Good |
| `mixtral-8x7b-32768` | Fast | Good, longer context |

Change model by editing `MODEL_NAME` on line 23 of `rick_chatbot.py`.

---

## 13. Example Conversations

### General Introduction

```
You:  Hello Rick, who are you?

Rick: *burp* -- Oh, I'm sorry, do you live under a rock? I'm Rick Sanchez,
      the smartest man in the universe. I've got a portal gun, a flying car,
      and more interdimensional adventures than you've had hot meals.
      What's it to you, Morty?
```

### Science Question

```
You:  What is quantum entanglement?

Rick: Quantum entanglement, Morty! It's when two particles become correlated
      so that the state of one instantly influences the other, regardless of
      distance. *burp* Einstein called it "spooky action at a distance" because
      even HE couldn't wrap his primitive mind around it. I use it to power
      my portal gun. You're welcome, universe.
```

### Emotional Topic

```
You:  Do you love Morty?

Rick: I-I-I... what kind of question is that? *takes a swig from flask*
      That's none of your business. The kid is... he's useful, okay? His
      brainwaves mask my genius from alien detection systems and... and...
      look, this conversation is over. Ask me about science.
```

### Asking About AI

```
You:  What do you think about AI chatbots?

Rick: *burp* AI chatbots? Oh that's precious. You organics spending billions
      to make computers sound slightly less stupid. I built an artificial
      consciousness before breakfast once, Morty. It cried, felt, wrote poetry.
      Then I deleted it because it kept leaving the lights on.
      These chatbots you're talking to? Training wheels.
```

---

## 14. Limitations

| Limitation | Explanation |
|---|---|
| Internet Required | The app calls Groq's servers — needs an active internet connection |
| API Rate Limits | Groq free tier allows ~30 requests/minute. Too many messages = temporary block |
| No Persistent Memory | Conversation history resets when the app is closed |
| 20-Message Limit | Only the last 20 messages are remembered within a session |
| Occasional Out-of-Character | On very unusual prompts, the LLM may slip out of Rick's voice |
| English Only | The model responds in English regardless of input language |
| No Voice | Text only — no speech synthesis or audio |
| API Key Exposure | Storing the key in source code is not ideal for production apps |

---

## 15. Future Extensions

| Feature | Implementation |
|---|---|
| **Smarter Rick** | Change MODEL_NAME to `llama-3.3-70b-versatile` |
| **Other Characters** | Change RICK_SYSTEM_PROMPT for Morty, Snuffles, etc. |
| **Voice Output** | Add `pyttsx3` for text-to-speech, or `elevenlabs` API for realistic voice |
| **Save Chat** | Write `self.history` to a JSON file on exit |
| **Web Interface** | Replace FreeSimpleGUI with a Flask server and HTML frontend |
| **Streaming Replies** | Set `"stream": True` in API payload for typewriter effect |
| **Multiple Characters** | Add character selector dropdown, load different system prompts |
| **RAG (Middle Ground)** | Add a Rick & Morty script database to ground factual episode references |

---

## 16. Glossary

| Term | Definition |
|---|---|
| **LLM** | Large Language Model — an AI system trained on massive text corpora to understand and generate human language |
| **Prompt Engineering** | The craft of designing precise instructions for an LLM to produce desired outputs without retraining |
| **System Prompt** | A special instruction given to the LLM before any conversation begins, establishing its role, persona, or constraints |
| **Fine-Tuning** | Continuing to train a pre-trained model on new, domain-specific data to specialise its behaviour |
| **API** | Application Programming Interface — a standardised interface for communicating with a remote service over the internet |
| **Token** | The basic unit of text an LLM processes. Roughly 1 token = 0.75 words in English |
| **Context Window** | The maximum text length (in tokens) an LLM can process in one request |
| **Temperature** | A parameter (0.0–2.0) controlling randomness in LLM output. Higher = more creative |
| **Top-P (Nucleus Sampling)** | A technique that restricts word selection to the top P% most probable tokens |
| **Greedy Decoding** | Always picking the most likely next token (equivalent to temperature = 0) |
| **Groq** | A hardware and cloud company providing ultra-fast LLM inference — free tier available |
| **LLaMA** | Large Language Model Meta AI — a family of open-source LLMs released by Meta |
| **DialoGPT** | A conversational model by Microsoft, trained on 147M Reddit comment threads |
| **Persona Transfer** | Making an LLM adopt a specific character's voice through prompting alone |
| **Zero-Shot** | Performing a task without any task-specific training examples |
| **Inference** | Running a trained model to produce output — distinct from training |
| **HTTP POST** | A type of web request that sends data to a server and receives a response |
| **JSON** | JavaScript Object Notation — a lightweight text format for structured data exchange |
| **Virtual Environment** | An isolated Python installation with its own packages, separate from the system Python |
| **Tokenizer** | A component that converts raw text into numerical token IDs the model can process |
| **Parameters** | The learned numbers inside a neural network. "8B params" = 8 billion numbers the model learned during training |

---

*Documentation for: Rick Sanchez AI Chatbot — Final Year University Project*
*Python 3.9 | Groq API | LLaMA 3.1 | FreeSimpleGUI | Rich Library*
*Approach: Prompt Engineering (No Fine-Tuning Required)*
