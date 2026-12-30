"""Core logic for the Rule-Based Chatbot.

Honest note: this is transparent pattern/intent matching written by
hand — not an LLM and not a trained machine-learning model. Each
intent has a list of regex patterns; the best-matching intent wins,
and anything unmatched gets a helpful fallback.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ChatReply:
    """One chatbot reply, with the intent that produced it."""

    message: str
    intent: str
    reply: str
    matched: bool  # False only for the fallback reply

    def to_dict(self) -> dict:
        return {
            "message": self.message,
            "intent": self.intent,
            "reply": self.reply,
            "matched": self.matched,
        }


@dataclass(frozen=True)
class Intent:
    name: str
    patterns: tuple[str, ...]
    reply: str


INTENTS: tuple[Intent, ...] = (
    Intent(
        "greeting",
        (r"\b(hi|hello|hey|salam|assalamualaikum|aoa)\b",),
        "Hello! I am Ali's rule-based chatbot. Ask me about Ali, his "
        "studies, his projects, or basic AI topics. Type 'help' to "
        "see what I can answer.",
    ),
    Intent(
        "who_is_ali",
        (r"who (is|are) (ali|you)", r"\bali\b.*\b(who|kon)\b",
         r"introduce (ali|yourself)", r"about ali"),
        "Ali Hasnain Raza is a BS Artificial Intelligence student at "
        "the University of Southern Punjab, from Kot Addu, Pakistan. "
        "He is building one AI project every day and sharing them on "
        "GitHub.",
    ),
    Intent(
        "university",
        (r"university", r"where.*(study|studies)", r"parhta|parhai"),
        "Ali studies at the University of Southern Punjab, where he is "
        "doing a BS in Artificial Intelligence.",
    ),
    Intent(
        "semester",
        (r"semester", r"which year", r"kon se semester"),
        "Ali is in the 3rd semester of his BS Artificial Intelligence "
        "degree.",
    ),
    Intent(
        "from_where",
        (r"where.*(from|live)", r"kot addu", r"kahan se"),
        "Ali is from Kot Addu, Pakistan.",
    ),
    Intent(
        "skills",
        (r"\bskills?\b", r"what can ali do", r"programming language"),
        "Ali knows basic Python and is learning to write professional "
        "Python for AI projects — clean structure, tests and honest "
        "documentation in every project.",
    ),
    Intent(
        "projects",
        (r"\bprojects?\b", r"what has ali built", r"portfolio"),
        "Ali builds one AI project every day. So far: an AI PDF "
        "Chatbot, a Sentiment Analyzer, a Resume Keyword Matcher, a "
        "Study Notes Summarizer, a Spam Message Detector, a Movie "
        "Recommender — and me, this Rule-Based Chatbot. All of them "
        "are on his GitHub.",
    ),
    Intent(
        "github",
        (r"github", r"\bcode\b.*where", r"repository|repo\b"),
        "You can see all of Ali's projects on GitHub: "
        "https://github.com/alihasnainraza",
    ),
    Intent(
        "goals",
        (r"\bgoals?\b", r"future|career|dream", r"job|freelanc"),
        "Ali has three goals: a good job, freelancing work, and "
        "building his own AI content brand — growing into an AI "
        "engineer through consistent, practical projects.",
    ),
    Intent(
        "what_is_ai",
        (r"what is (ai|artificial intelligence)", r"\bai\b.*matlab"),
        "Artificial Intelligence is about making computers do tasks "
        "that normally need human intelligence — understanding "
        "language, recognising patterns, making decisions. Ali's "
        "projects are small, practical steps in that direction.",
    ),
    Intent(
        "machine_learning",
        (r"machine learning", r"\bml\b", r"deep learning"),
        "Machine learning is a part of AI where a model learns "
        "patterns from data instead of following hand-written rules. "
        "I am the opposite: my answers come from rules a human wrote. "
        "Ali's roadmap includes trained ML models in later projects.",
    ),
    Intent(
        "how_do_you_work",
        (r"how do you work", r"are you (an? )?(llm|ai|chatgpt|real)",
         r"kaise kaam"),
        "I am a rule-based chatbot, not an LLM. I match your message "
        "against hand-written patterns for each topic (an 'intent') "
        "and reply with a prepared answer. If nothing matches, I say "
        "so honestly instead of making something up.",
    ),
    Intent(
        "learn_python",
        (r"learn python", r"python.*(learn|start|seekh)"),
        "A good way to learn Python: master the basics (variables, "
        "loops, functions), then build small projects and put them on "
        "GitHub. That is exactly the path Ali is following — one "
        "project every day.",
    ),
    Intent(
        "thanks",
        (r"\b(thanks|thank you|shukriya|great|nice|awesome)\b",),
        "You are welcome! Anything else about Ali or AI studies?",
    ),
    Intent(
        "bye",
        (r"\b(bye|goodbye|allah hafiz|see you)\b",),
        "Allah Hafiz! Thanks for chatting. Follow Ali's daily AI "
        "projects on GitHub: https://github.com/alihasnainraza",
    ),
    Intent(
        "help",
        (r"\bhelp\b", r"what can you do", r"options|menu"),
        "You can ask me: Who is Ali? Which university? What projects "
        "has he built? What is AI? What is machine learning? How do "
        "you work? What are his goals?",
    ),
)

FALLBACK = (
    "I do not have an answer for that yet — I only know my prepared "
    "topics. Try asking about Ali, his university, his projects, or "
    "basic AI. Type 'help' to see the list."
)


def _normalize(message: str) -> str:
    return re.sub(r"\s+", " ", message.strip().lower())


def respond(message: str) -> ChatReply:
    """Reply to one message by intent matching, with a fallback."""
    if not message or not message.strip():
        raise ValueError("message must not be empty")
    text = _normalize(message)

    best: Intent | None = None
    best_score = 0
    for intent in INTENTS:
        for pattern in intent.patterns:
            match = re.search(pattern, text)
            if match:
                # Longer matches are more specific, so they win ties
                # (e.g. "what is machine learning" beats a bare "ai").
                score = len(match.group(0))
                if score > best_score:
                    best, best_score = intent, score

    if best is None:
        return ChatReply(message=message, intent="fallback",
                         reply=FALLBACK, matched=False)
    return ChatReply(message=message, intent=best.name,
                     reply=best.reply, matched=True)
