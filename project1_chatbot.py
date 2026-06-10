"""
============================================================
PROJECT 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit | Batch 2026
============================================================
Architecture  : IPO Model (Input → Process → Output)
Logic Pattern : Dictionary-based O(1) lookup (not if-elif ladder)
Key Features  : Input sanitization, continuous loop, exit strategy,
                5+ intents, multi-keyword matching, fallback response
============================================================
"""

# ─────────────────────────────────────────────
# KNOWLEDGE BASE  (Dictionary – O(1) lookup)
# ─────────────────────────────────────────────
KNOWLEDGE_BASE = {
    # Greetings
    "hello"       : "Hello! Welcome to DecodeLabs Assistant. How can I help you today?",
    "hi"          : "Hi there! I'm your DecodeLabs AI assistant. What can I do for you?",
    "hey"         : "Hey! Good to see you. How can I assist you today?",
    "good morning": "Good morning! Hope you're having a great day. How can I help?",
    "good evening": "Good evening! How can I assist you?",

    # About DecodeLabs
    "who are you"          : "I'm the DecodeLabs Rule-Based AI Chatbot — a deterministic logic engine built for Project 1 of the Industrial Training Kit.",
    "what are you"         : "I'm a rule-based AI chatbot. I use dictionary-based lookup logic to match your inputs to predefined responses.",
    "what is decodelabs"   : "DecodeLabs is an industrial training platform that helps students build real-world AI projects from scratch. Visit www.decodelabs.tech to learn more.",
    "tell me about yourself": "I'm a rule-based chatbot powered by a knowledge base dictionary. I handle greetings, general queries, and AI-related questions with O(1) lookup efficiency.",

    # AI / Tech Topics
    "what is ai"              : "Artificial Intelligence is the simulation of human intelligence in machines. It allows computers to learn, reason, and make decisions.",
    "what is machine learning": "Machine Learning is a subset of AI where systems learn patterns from data and improve their performance over time — without being explicitly programmed.",
    "what is deep learning"   : "Deep Learning uses multi-layered neural networks to process vast amounts of data. It powers image recognition, speech recognition, and LLMs.",
    "what is python"          : "Python is the most popular programming language for AI and Data Science. Its rich ecosystem (NumPy, Pandas, Scikit-learn, TensorFlow) makes it ideal for ML projects.",
    "what is nlp"             : "Natural Language Processing (NLP) is a branch of AI that helps computers understand, interpret, and generate human language — like what I'm doing right now!",
    "what is a neural network": "A neural network is a system of interconnected nodes (neurons) inspired by the human brain. It learns by adjusting the weights between nodes based on training data.",

    # Project-related
    "what is project 1"  : "Project 1 is the Rule-Based AI Chatbot — your foundation phase at DecodeLabs. You build a deterministic chatbot using dictionary lookup and control flow logic.",
    "what is project 2"  : "Project 2 is Data Classification Using AI — you train a KNN model on the Iris dataset, evaluate it with a confusion matrix and F1-score.",
    "what is project 3"  : "Project 3 is AI Recommendation Logic — you build a content-based filtering engine using TF-IDF vectorisation and cosine similarity.",
    "what is project 4"  : "Project 4 is Image & Text Recognition — you implement recognition tasks using pre-trained models and AI libraries.",

    # Help / Support
    "help"        : "Sure! You can ask me about AI concepts, DecodeLabs projects, Python, or just have a chat. Type 'quit' or 'exit' to leave.",
    "commands"    : "Available topics: AI, Machine Learning, Deep Learning, Python, NLP, Neural Networks, Projects 1-4, About DecodeLabs, and general greetings.",
    "thank you"   : "You're welcome! Feel free to ask anything else.",
    "thanks"      : "Glad I could help! Anything else you'd like to know?",

    # Wellbeing / Casual
    "how are you"          : "I'm a rule-based bot, so I'm always running at 100% logic capacity! How can I help you?",
    "what can you do"      : "I can answer questions about AI, ML, DecodeLabs projects, and Python. I also handle greetings and general conversation.",
    "are you a real ai"    : "I'm a deterministic rule-based AI — not probabilistic like GPT. I have zero hallucination risk because every response is hard-coded logic!",
    "what is the ipo model": "The IPO model is Input → Process → Output. For this chatbot: Input = your message, Process = dictionary lookup + intent matching, Output = my response.",
}

# Synonym / alias mapping → maps alternate phrasings to a canonical key
ALIASES = {
    "sup"                   : "hey",
    "hiya"                  : "hi",
    "howdy"                 : "hello",
    "morning"               : "good morning",
    "evening"               : "good evening",
    "who r u"               : "who are you",
    "what r u"              : "what are you",
    "ml"                    : "what is machine learning",
    "dl"                    : "what is deep learning",
    "artificial intelligence": "what is ai",
    "natural language"      : "what is nlp",
    "thx"                   : "thanks",
    "ty"                    : "thank you",
    "p1"                    : "what is project 1",
    "p2"                    : "what is project 2",
    "p3"                    : "what is project 3",
    "p4"                    : "what is project 4",
}

EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye", "farewell", "stop", "end", "q"}
FALLBACK_RESPONSE = (
    "I don't have a rule for that yet! Try asking about AI, Machine Learning, "
    "DecodeLabs projects, or Python. Type 'help' for a list of topics."
)

# ─────────────────────────────────────────────
# PHASE 1 – INPUT SANITIZATION
# ─────────────────────────────────────────────
def sanitize(raw_input: str) -> str:
    """Lowercase and strip whitespace — normalizes all inputs."""
    return raw_input.lower().strip()

# ─────────────────────────────────────────────
# PHASE 2 – PROCESS (Similarity / Intent Match)
# ─────────────────────────────────────────────
def match_intent(clean_input: str) -> str:
    """
    Multi-stage lookup:
      1. Exact match in KNOWLEDGE_BASE        → O(1)
      2. Alias resolution                     → O(1)
      3. Substring scan (partial match)       → O(n) fallback
      4. Fallback response
    """
    # Stage 1: Exact match
    if clean_input in KNOWLEDGE_BASE:
        return KNOWLEDGE_BASE[clean_input]

    # Stage 2: Alias resolution
    if clean_input in ALIASES:
        canonical_key = ALIASES[clean_input]
        return KNOWLEDGE_BASE.get(canonical_key, FALLBACK_RESPONSE)

    # Stage 3: Partial / keyword match
    for key in KNOWLEDGE_BASE:
        if key in clean_input or clean_input in key:
            return KNOWLEDGE_BASE[key]

    return FALLBACK_RESPONSE

# ─────────────────────────────────────────────
# PHASE 3 – OUTPUT (Response Generation)
# ─────────────────────────────────────────────
def generate_response(user_input: str) -> str | None:
    """Full pipeline: sanitize → exit check → match → return."""
    clean = sanitize(user_input)

    # Exit strategy
    if clean in EXIT_COMMANDS:
        print("\nChatbot: Goodbye! Keep building and stay curious. See you at DecodeLabs! 🚀")
        return None  # Signal to break the loop

    return match_intent(clean)

# ─────────────────────────────────────────────
# HEARTBEAT: INFINITE LOOP
# ─────────────────────────────────────────────
def run_chatbot():
    print("=" * 60)
    print("  DecodeLabs AI Chatbot | Project 1 | Rule-Based Engine")
    print("=" * 60)
    print("  Type 'help' for available topics.")
    print("  Type 'exit' or 'quit' to end the session.")
    print("=" * 60)
    print()

    while True:
        try:
            raw_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print("\nChatbot: Session interrupted. Goodbye!")
            break

        if not raw_input.strip():
            print("Chatbot: Please type something — I'm listening!\n")
            continue

        response = generate_response(raw_input)

        if response is None:
            break  # Kill command received

        print(f"Chatbot: {response}\n")

# ─────────────────────────────────────────────
# DEMO MODE (non-interactive for submission)
# ─────────────────────────────────────────────
def run_demo():
    """Runs a scripted demo conversation to showcase all features."""
    print("=" * 60)
    print("  DecodeLabs AI Chatbot | Project 1 | DEMO MODE")
    print("=" * 60)

    demo_inputs = [
        "hello",
        "what is ai",
        "what is machine learning",
        "what is project 1",
        "what is the ipo model",
        "are you a real ai",
        "help",
        "what is python",
        "tell me about yourself",
        "thank you",
        "this is a random unknown query 12345",
        "bye",
    ]

    for user_msg in demo_inputs:
        print(f"You    : {user_msg}")
        response = generate_response(user_msg)
        if response is None:
            break
        print(f"Chatbot: {response}\n")

# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv or True:   # Always demo for submission
        run_demo()
    else:
        run_chatbot()    # Interactive mode: remove 'or True' above
