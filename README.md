# Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training | Project 1

A deterministic, rule-based AI chatbot designed using the **IPO (Input → Process → Output)** model. This chatbot is implemented with high efficiency utilizing a dictionary-based $O(1)$ lookup pattern rather than a complex and hard-to-maintain if-elif ladder.

## Key Features
- **Input Sanitization**: Normalizes user input (lowercasing, whitespace removal) to ensure robust matching.
- **Continuous Conversation Loop**: Keeps the session active until the user triggers one of the exit keywords (`exit`, `quit`, etc.).
- **O(1) Dictionary Lookup**: Matches inputs directly to responses for instant lookups.
- **Synonym & Alias Mapping**: Resolves shorthand phrasing and synonyms (e.g., "sup", "ml", "dl", "thx") to canonical keys.
- **Multi-Stage Intent Matcher**:
  1. Exact Match check
  2. Shorthand Alias resolution
  3. Keyword/Substring scan fallback
  4. Context-aware fallback response

## Tech Stack
- **Python 3.x** (Standard Library only)

## How to Run
Run the script interactively in your terminal:
```bash
python project1_chatbot.py
```
