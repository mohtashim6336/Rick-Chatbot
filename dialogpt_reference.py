#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rick Sanchez Chatbot — DialoGPT Fine-Tuning Reference Code
===========================================================
This file shows the OLD approach (fine-tuning DialoGPT) for reference/comparison.
It is NOT the recommended approach for this project.

Compare:
  OLD: Fine-tuning DialoGPT (this file)     → Requires GPU, dataset, hours of training
  NEW: Prompt Engineering with Groq (easy)   → Instant, free, flexible, better results
"""

# NOTE: This requires transformers, torch — these are heavy dependencies
# To install: pip install transformers torch (may take 30+ min and several GB)

"""
=== APPROACH COMPARISON ===

┌─────────────────────┬──────────────────────────┬──────────────────────────┐
│ Factor              │ Fine-Tuning (Old Way)     │ Prompt Engineering (New) │
├─────────────────────┼──────────────────────────┼──────────────────────────┤
│ Setup Time          │ Hours                    │ Minutes                  │
│ GPU Required        │ Yes (or very slow CPU)   │ No                       │
│ Dataset Needed      │ Yes (Rick dialogues CSV) │ No                       │
│ Training Cost       │ $5-50+ (cloud GPU)       │ Free                     │
│ Code Complexity     │ 200+ lines               │ 50 lines                 │
│ Response Quality    │ Repetitive, limited      │ Creative, nuanced        │
│ Customization       │ Requires retraining      │ Edit system prompt only  │
│ Maintenance         │ Hard                     │ Easy                     │
│ Libraries           │ transformers, torch, etc │ requests only            │
└─────────────────────┴──────────────────────────┴──────────────────────────┘
"""

DIALOGPT_CODE_REFERENCE = '''
# ══════════════════════════════════════════════════════════
# OLD APPROACH: DialoGPT Fine-Tuning (Reference Only)
# ══════════════════════════════════════════════════════════

# Step 1: Install dependencies (very heavy)
# pip install transformers torch datasets pandas

import pandas as pd
import torch
from transformers import (
    AutoModelForCausalLM, 
    AutoTokenizer,
    TrainingArguments,
    Trainer
)
from datasets import Dataset

# ── Step 2: Load Rick & Morty Dataset ────────────────────
# Dataset: Rick and Morty script CSV
# Download from: https://github.com/ricksanchez-bot/rick-morty-dialog
# or kaggle.com (search "rick and morty dialog")

def load_rick_dataset(csv_path: str) -> pd.DataFrame:
    """
    Expects a CSV with columns: [character, line]
    Filter only Rick's lines for fine-tuning.
    """
    df = pd.read_csv(csv_path)
    
    # Filter Rick's lines
    rick_lines = df[df["character"] == "Rick"].reset_index(drop=True)
    
    # Create conversation pairs: [context, response]
    pairs = []
    for i in range(1, len(rick_lines)):
        context = rick_lines.iloc[i-1]["line"]
        response = rick_lines.iloc[i]["line"]
        pairs.append({"context": str(context), "response": str(response)})
    
    return pd.DataFrame(pairs)


# ── Step 3: Tokenize Data ─────────────────────────────────
def tokenize_function(examples, tokenizer, max_length=512):
    """Format data for DialoGPT training."""
    inputs = []
    for ctx, resp in zip(examples["context"], examples["response"]):
        text = ctx + tokenizer.eos_token + resp + tokenizer.eos_token
        inputs.append(text)
    
    tokenized = tokenizer(
        inputs,
        truncation=True,
        max_length=max_length,
        padding="max_length",
        return_tensors="pt"
    )
    tokenized["labels"] = tokenized["input_ids"].clone()
    return tokenized


# ── Step 4: Fine-Tune DialoGPT ────────────────────────────
def finetune_dialogpt(dataset_path: str, output_dir: str = "./rick_model"):
    """
    Fine-tune DialoGPT-medium on Rick's dialogues.
    This takes 2-4 hours on a GPU, much longer on CPU.
    """
    # Load pretrained model
    model_name = "microsoft/DialoGPT-medium"  # or DialoGPT-small for testing
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    
    tokenizer.pad_token = tokenizer.eos_token
    
    # Load and prepare dataset
    df = load_rick_dataset(dataset_path)
    dataset = Dataset.from_pandas(df)
    
    # Tokenize
    tokenized = dataset.map(
        lambda x: tokenize_function(x, tokenizer),
        batched=True,
        remove_columns=["context", "response"]
    )
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=3,
        per_device_train_batch_size=4,      # Reduce if OOM
        per_device_eval_batch_size=4,
        warmup_steps=500,
        weight_decay=0.01,
        logging_dir="./logs",
        logging_steps=100,
        save_steps=500,
        learning_rate=5e-5,
        fp16=torch.cuda.is_available(),     # Use mixed precision if GPU available
    )
    
    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized,
    )
    
    print("Starting fine-tuning... (This will take a while)")
    trainer.train()
    
    # Save the model
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    print(f"Model saved to {output_dir}")
    
    return model, tokenizer


# ── Step 5: Generate Responses ───────────────────────────
def chat_with_finetuned_rick(model, tokenizer, user_input: str, 
                             chat_history_ids=None) -> tuple:
    """Generate a response from the fine-tuned model."""
    
    # Encode the user input
    new_user_input_ids = tokenizer.encode(
        user_input + tokenizer.eos_token, 
        return_tensors="pt"
    )
    
    # Append to chat history
    if chat_history_ids is not None:
        bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1)
    else:
        bot_input_ids = new_user_input_ids
    
    # Generate response
    chat_history_ids = model.generate(
        bot_input_ids,
        max_length=1000,
        do_sample=True,
        top_k=100,
        top_p=0.7,
        temperature=0.8,
        pad_token_id=tokenizer.eos_token_id
    )
    
    # Decode response
    response = tokenizer.decode(
        chat_history_ids[:, bot_input_ids.shape[-1]:][0],
        skip_special_tokens=True
    )
    
    return response, chat_history_ids


# ── PROBLEMS WITH THIS APPROACH ──────────────────────────
"""
1. DialoGPT generates generic text, hard to enforce Rick's personality
2. Requires a good Rick & Morty dialogue dataset 
3. Training takes hours even with GPU
4. Model file is 350MB+ to store
5. Generated text is often repetitive and low quality
6. No easy way to update — must retrain
7. Hard to control output format and length

THE NEW WAY (in rick_chatbot.py) solves ALL of these problems
using just a well-crafted system prompt!
"""

# To load and use the fine-tuned model later:
# model = AutoModelForCausalLM.from_pretrained("./rick_model")
# tokenizer = AutoTokenizer.from_pretrained("./rick_model")
'''

def main():
    print("DialoGPT Reference Code — This approach is NOT used.")
    print("See rick_chatbot.py for the modern prompt engineering approach.")
    print("\nThis file exists to compare OLD vs NEW approaches:")
    print(DIALOGPT_CODE_REFERENCE[:500] + "...")

if __name__ == "__main__":
    main()
