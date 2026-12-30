# 🤖 Rule-Based Chatbot

Ask it about **Ali, his AI studies and his projects** — it matches
your message to a topic and replies instantly. Anything outside its
topics gets an honest "I don't know that yet" instead of a made-up
answer.

Built by **Ali Hasnain Raza**, BS Artificial Intelligence student at
the University of Southern Punjab, Pakistan. Day 7 of my daily AI
project series.

## How it works

Honest note: this is **rule-based pattern matching**, not an LLM and
not a trained machine-learning model. No API key, no internet —
only the Python standard library.

1. **Intents** — each topic (greeting, who is Ali, university,
   projects, what is AI, machine learning, goals, …) is an *intent*
   with a list of regex patterns and one prepared reply.
2. **Matching** — your message is lower-cased and checked against
   every pattern. The longest match wins, because a longer match is
   more specific: "what is machine learning in AI?" correctly goes
   to the machine-learning intent, not the generic AI one.
3. **Fallback** — if nothing matches, the bot says so and suggests
   topics it does know, instead of guessing.

This is how chatbots worked before LLMs — and the intent idea is
still the backbone of many real support bots today.

## Run it

```bash
# Built-in demo conversation
PYTHONPATH=src python -m rule_based_chatbot.cli --demo

# Ask one question
PYTHONPATH=src python -m rule_based_chatbot.cli --message "Who is Ali?"

# Interactive chat (type 'help' for topics, 'bye' to exit)
PYTHONPATH=src python -m rule_based_chatbot.cli

# Machine-readable output
PYTHONPATH=src python -m rule_based_chatbot.cli --demo --json
```

Example output:

```text
You: Who is Ali?
Bot [who_is_ali]: Ali Hasnain Raza is a BS Artificial Intelligence
student at the University of Southern Punjab, from Kot Addu,
Pakistan. He is building one AI project every day and sharing them
on GitHub.

You: Can you book me a flight to Dubai?
Bot [fallback]: I do not have an answer for that yet — I only know
my prepared topics. ...
```

## Run the tests

```bash
PYTHONPATH=src python -m unittest discover -s tests
```

14 tests, all passing.

## Project structure

```text
rule-based-chatbot/
├── requirements.txt               # no dependencies — stdlib only
├── src/rule_based_chatbot/
│   ├── core.py                    # intents, pattern matching, fallback
│   └── cli.py                     # demo / one question / interactive
├── tests/test_core.py
└── content/content_pack.md        # voiceover script + social drafts
```

## Limitations

- It only answers its prepared topics, in English (with a few Roman
  Urdu keywords). New topics need new intents written by hand.
- It has no memory of earlier messages and cannot generate new text.
- Pattern matching can miss unusual phrasings of a known question.

## Roadmap

- [ ] More intents (admissions, courses, contact)
- [ ] Roman Urdu questions
- [ ] Name capture ("my name is …") and simple conversation memory
- [ ] Compare with an ML intent classifier (Naive Bayes)

## Connect

- GitHub: https://github.com/alihasnainraza
