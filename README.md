# 🧪 Rick Sanchez Chatbot — Final Year Project

> *"Wubba lubba dub dub! I made a chatbot in like 11 seconds. The hard part was dumbing it down enough for humans to use."* — Rick Sanchez, C-137

A character chatbot resembling **Rick Sanchez** from *Rick and Morty*, built using **Prompt Engineering** with a modern LLM API.

---

## 📁 Project Files

```
uni chatbot/
│
├── rick_chatbot.py          ← Main chatbot (terminal / CLI)
├── rick_gui.py              ← Desktop GUI version (pretty!)
├── setup.py                 ← Interactive setup (API key + model)
├── dialogpt_reference.py    ← Old DialoGPT approach (comparison)
├── requirements.txt         ← Dependencies
└── README.md                ← This file
```

---

## 🚀 Quick Start

### Step 1 — Get a FREE Groq API Key (30 seconds)

1. Go to **[https://console.groq.com](https://console.groq.com)**
2. Sign up (no credit card needed!)
3. Click **"API Keys"** → **"Create API Key"**
4. Copy the key

### Step 2 — Configure the Key

Run the interactive setup:
```bash
python setup.py
```
OR manually open `rick_chatbot.py` and replace line ~39:
```python
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")
# Change to:
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "gsk_xxxxxxxxxxxxxxxxxxxx")
```

### Step 3 — Run the Chatbot

**Terminal version (with Rich UI):**
```bash
python rick_chatbot.py
```

**Desktop GUI version:**
```bash
python rick_gui.py
```

---

## 🤖 Approach: Prompt Engineering (The Modern Way)

This project uses **Prompt Engineering** instead of fine-tuning:

| Feature | Prompt Engineering ✅ | Fine-Tuning DialoGPT ❌ |
|---|---|---|
| Setup time | ~5 minutes | ~4 hours |
| GPU required | No | Yes |
| Dataset needed | No | Yes (Rick dialogues CSV) |
| Training cost | Free | $5–50+ cloud GPU |
| Response quality | Excellent | Repetitive/Limited |
| Customization | Edit prompt only | Must retrain |
| Storage | 0 MB | 350MB+ model files |

### How Prompt Engineering Works

```
┌─────────────────────────────────────────────────────┐
│                  System Prompt                       │
│  "You are Rick Sanchez, genius scientist...         │
│   Use his speech style: burp, catchphrases..."      │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│             LLaMA-3 8B (via Groq API)               │
│          (pretrained on internet text)               │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│          Rick Sanchez Response 🧪                   │
│  "*burp* — That's the dumbest question I've         │
│   heard today. And I've talked to Morty."           │
└─────────────────────────────────────────────────────┘
```

---

## 🧠 NLP Concepts Demonstrated

### 1. System Prompts / Few-Shot Prompting
The entire Rick personality is encoded in a **system prompt** — a set of instructions that "conditions" the model's behavior before any user input.

```python
RICK_SYSTEM_PROMPT = """You are Rick Sanchez...
- You burp mid-sentence (*burp*)
- You use "Wubba lubba dub dub!"
- You are deeply cynical but care about family...
"""
```

### 2. Conversational Context Windows
Each API call includes the **full conversation history**, allowing Rick to remember what was said:

```python
messages = [system_message] + conversation_history
# This is how models appear to "remember" previous turns
```

### 3. Temperature & Sampling Parameters
- **temperature=0.85** — Higher = more creative/random (perfect for Rick's chaos)
- **top_p=0.9** — Nucleus sampling for natural diversity
- **max_tokens=300** — Controls response length

### 4. Turn-Based Dialogue Management
Tracks `conversation_history` as a list of role/content pairs, matching the OpenAI API format used by most modern LLMs.

---

## 📊 Technical Architecture

```
User Input
    │
    ▼
┌──────────────┐
│ rick_chatbot │  ← Python script
│ .py          │
└──────┬───────┘
       │ HTTP POST (JSON)
       ▼
┌──────────────────────────┐
│   Groq API               │
│   api.groq.com           │
│   /v1/chat/completions   │
└──────────┬───────────────┘
           │ JSON Response
           ▼
┌──────────────────────────┐
│   LLaMA-3 8B Model       │
│   (hosted by Groq)       │
│   ~500 tokens/sec        │
└──────────────────────────┘
           │
           ▼
    Rick's Response
    (rendered in terminal 
     or GUI window)
```

---

## 📚 Comparison: Old vs New Approach

### DialoGPT Fine-Tuning (Old — `dialogpt_reference.py`)
```python
# Required:
from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer
# Steps:
# 1. Download Rick & Morty dialogue dataset (CSV)
# 2. Preprocess into conversation pairs
# 3. Tokenize with DialoGPT tokenizer
# 4. Fine-tune for 3 epochs (hours on GPU)
# 5. Save 350MB model
# 6. Load and run
```

**Problems:** Repetitive output, requires GPU, hours to train, 350MB file.

### Prompt Engineering (New — `rick_chatbot.py`)
```python
# Required:
import requests
# Steps:
# 1. Write a good system prompt describing Rick
# 2. Call API with user message + history  
# 3. Get response instantly
```

**Result:** Better quality, free, instant, flexible.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.9 |
| LLM API | Groq (LLaMA-3 8B) |
| Terminal UI | `rich` library |
| Desktop GUI | `FreeSimpleGUI` |
| HTTP Client | `requests` |
| Data Format | JSON (OpenAI API format) |
| Virtual Env | Python 3.9 venv (gemini) |

---

## 💬 Example Conversation

```
🧪 Rick: *burp* — Oh great, another human wants to talk to me.
         What do you want? Make it quick.

👤 You:  What do you think about AI?

🧪 Rick: AI? AI is the training wheels of intelligence. *burp*
         Real intelligence — MY intelligence — doesn't need 
         gradient descent and 200 petaflops to figure out 
         that Morty is an idiot. It's just... obvious.
         But sure, keep playing with your little chatbots.
         Wubba lubba dub dub!
```

---

## ⚠️ Troubleshooting

**"Invalid API Key" error:**
→ Double-check the key at [console.groq.com](https://console.groq.com)

**"Connection error":**
→ Check your internet connection

**"Rate limit" error:**
→ Groq free tier has generous limits, wait a few seconds

**GUI doesn't open:**
→ Run `pip install FreeSimpleGUI` in the gemini venv

---

## 📝 Academic Notes

This project demonstrates:
1. **Character-based NLP** using persona prompting
2. **Conversational AI** with multi-turn dialogue management  
3. **Modern LLM utilization** without training infrastructure
4. **Comparison** of fine-tuning vs prompt engineering approaches
5. **Practical API integration** using REST HTTP calls

The DialoGPT fine-tuning reference (`dialogpt_reference.py`) is included purely for academic comparison to show how the field has evolved — from expensive fine-tuning to lightweight prompt engineering.

---

*Made for Final Year Project | NLP & AI Chatbot Demo | Python 3.9*
