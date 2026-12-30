"""Command-line interface for the Rule-Based Chatbot.

Examples:
    PYTHONPATH=src python -m rule_based_chatbot.cli --demo
    PYTHONPATH=src python -m rule_based_chatbot.cli --message "Who is Ali?"
    PYTHONPATH=src python -m rule_based_chatbot.cli   # interactive chat
"""

from __future__ import annotations

import argparse
import json
import sys

from .core import ChatReply, respond

DEMO_MESSAGES = [
    "Hello!",
    "Who is Ali?",
    "Which university does he study at?",
    "What projects has he built?",
    "What is machine learning?",
    "Can you book me a flight to Dubai?",
]


def format_reply(result: ChatReply) -> str:
    return f"You: {result.message}\nBot [{result.intent}]: {result.reply}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Chat with a rule-based bot about Ali and AI studies.")
    parser.add_argument("--message", help="One message to answer")
    parser.add_argument("--demo", action="store_true",
                        help="Run a built-in demo conversation")
    parser.add_argument("--json", action="store_true",
                        help="Print machine-readable JSON")
    args = parser.parse_args(argv)

    if args.demo:
        messages = DEMO_MESSAGES
    elif args.message:
        messages = [args.message]
    elif args.json:
        parser.error("--json needs --demo or --message")
    else:
        print("Rule-Based Chatbot — type 'bye' to exit, 'help' for topics.")
        while True:
            try:
                message = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return 0
            if not message:
                continue
            result = respond(message)
            print(f"Bot: {result.reply}")
            if result.intent == "bye":
                return 0

    try:
        results = [respond(message) for message in messages]
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps([r.to_dict() for r in results], indent=2))
    else:
        print("\n\n".join(format_reply(r) for r in results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
