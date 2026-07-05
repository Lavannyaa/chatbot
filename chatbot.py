
responses = {
    # Greetings
    "hello":       "Hey there! I'm DecoBot. How can I assist you today?",
    "hi":          "Hi! Welcome to DecodeLabs. What do you need help with?",
    "hey":         "Hey! Great to see you. Ask me anything!",

    # Identity
    "who are you": "I'm DecoBot, a rule-based AI chatbot built at DecodeLabs.",
    "what are you":"I'm a rule-based chatbot — pure logic, zero hallucinations!",

    # Help / Info
    "help":        "I can answer questions about DecodeLabs and AI basics. Try: 'what is ai'.",
    "what is ai":  "AI is the simulation of human intelligence by machines using logic, data, and rules.",
    "what is ml":  "Machine Learning is a subset of AI where systems learn from data automatically.",

    # DecodeLabs info
    "about decodelabs": "DecodeLabs is an industrial training platform that turns students into AI engineers through real projects.",
    "contact":     "Reach DecodeLabs at decodelabs.tech@gmail.com or +91 89330 06408.",

    # Small talk
    "how are you": "I'm a program, so always at 100%! How about you?",
    "thanks":      "You're welcome! Keep building great things.",
    "thank you":   "My pleasure! Let me know if you need anything else.",

    # Exit is handled separately (see loop below)
}

# ── PHASE 1: INPUT & SANITIZATION ───────────────────────────
def get_clean_input():
    """Read user input and normalise it (lowercase + strip whitespace)."""
    raw_input_ = input("You: ")
    clean_input = raw_input_.lower().strip()
    return clean_input

# ── PHASE 2: PROCESS — Intent Matching ──────────────────────
def get_response(user_input):
    """Look up the response; return fallback if intent is unknown."""
    return responses.get(user_input, "I don't understand that yet. Try 'help' to see what I can do!")

# ── PHASE 3: OUTPUT — Main Loop (The Heartbeat) ─────────────
def run_chatbot():
    print("=" * 55)
    print("  DecoBot — Rule-Based AI Chatbot | DecodeLabs 2026")
    print("  Type 'exit' or 'quit' to end the session.")
    print("=" * 55)

    # Infinite loop — stays alive until the Kill Command
    while True:
        user_input = get_clean_input()

        # EXIT STRATEGY — clean break command
        if user_input in ("exit", "quit", "bye"):
            print("DecoBot: Goodbye! Keep coding and stay curious. 🚀")
            break

        # Skip empty input gracefully
        if not user_input:
            print("DecoBot: Please type something!")
            continue

        # Generate and display response
        reply = get_response(user_input)
        print(f"DecoBot: {reply}\n")

# ── Entry Point ──────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
