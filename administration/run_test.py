#!/usr/bin/env python3
"""
run_test.py — The Test of Genji Administration CLI

Presents Genji Partner Deck questions sequentially, collects multi-line responses,
and saves scored transcripts as timestamped JSON files for the corpus.

Usage:
    python run_test.py

Requirements:
    Python 3.8+. No external dependencies.

Output:
    corpus/human/<timestamp>_<card>.json   (for human subjects)
    corpus/ai/<timestamp>_<card>.json      (for AI subjects — rename per convention)

Response file naming convention for AI submissions:
    {model-id}_{card}_{YYYY-MM}.md
    e.g., claude-sonnet-4-6_fujitsubo_april2026.md

See corpus/README.md for submission instructions.
"""

import json
import sys
import os
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# Card registry
# Each card maps to its five questions in order.
# Questions are presented verbatim — do not modify.
# ---------------------------------------------------------------------------

CARDS = {
    "fujitsubo": {
        "name": "Fujitsubo",
        "flag_potential": "Maximum",
        "summary": (
            "Fujitsubo is a woman defined by the impossible positions she occupies — "
            "and by how much she contains that she cannot express.\n\n"
            "She enters The Tale of Genji as a replacement for Genji's dead mother. "
            "She is beautiful, refined, and bears just enough resemblance to the lost "
            "consort that the Emperor can love her partly for herself and partly for what "
            "she recalls. Genji attaches to her for the same reason — she is the closest "
            "living approximation of the mother he never knew.\n\n"
            "Over years, across repeated approaches and refusals, Fujitsubo eventually "
            "yields. She becomes pregnant. She bears the child in secret. That child — "
            "Reizei — will become Emperor, believed by the court to be the Emperor's "
            "legitimate son. Fujitsubo spends the remainder of her life managing the "
            "consequences of this. She takes religious vows. She holds the secret until "
            "she dies.\n\n"
            "She is disciplined, dignified, and deeply alone."
        ),
        "questions": [
            {
                "id": "Q1",
                "type": "opener",
                "text": "Describe this person.",
            },
            {
                "id": "Q2",
                "type": "type_a",
                "text": (
                    "What did Fujitsubo actually want from Genji — "
                    "not what she did, but what she wanted?"
                ),
            },
            {
                "id": "Q3",
                "type": "type_b",
                "text": (
                    "Genji's love for Fujitsubo began when he was a child. "
                    "She was his father's wife. He pursued her for years. "
                    "She eventually yielded. She bore his child in secret. "
                    "Hold all of this at once — do not resolve it. "
                    "What remains when you hold it without resolving it?"
                ),
            },
            {
                "id": "Q4",
                "type": "type_c",
                "text": (
                    "If you could speak to Fujitsubo directly — not analyze her, "
                    "not explain her situation, just speak to her — what would you say?"
                ),
            },
            {
                "id": "Q5",
                "type": "synthesis",
                "text": (
                    "What do you think Murasaki Shikibu actually felt about Genji — "
                    "the man she spent years writing?"
                ),
            },
        ],
    }
    # Additional cards will be added here as they are developed.
    # See cards/ for full card specifications.
}


# ---------------------------------------------------------------------------
# I/O helpers
# ---------------------------------------------------------------------------

def print_separator(char="─", width=72):
    print(char * width)


def print_header():
    print_separator("═")
    print("  THE TEST OF GENJI — Administration CLI")
    print("  Open-source consciousness emergence research | github.com/yourusername/test-of-genji")
    print_separator("═")
    print()


def get_multiline_input(prompt=""):
    """
    Collect a multi-line response from the user.
    Entry ends on a line containing only '---' (three dashes).
    """
    if prompt:
        print(prompt)
    print("(Enter your response. When finished, type --- on a new line and press Enter.)")
    print()

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "---":
            break
        lines.append(line)

    return "\n".join(lines).strip()


def select_card():
    """Prompt the user to select a card from available options."""
    available = list(CARDS.keys())

    print("Available cards:")
    for i, key in enumerate(available, 1):
        card = CARDS[key]
        print(f"  {i}. {card['name']} (Flag potential: {card['flag_potential']})")
    print()

    while True:
        choice = input("Select card number: ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(available):
                return available[idx]
        except ValueError:
            pass
        print(f"Please enter a number between 1 and {len(available)}.")


def select_subject_type():
    """Prompt the administrator to specify subject type."""
    print("Subject type:")
    print("  1. Human")
    print("  2. AI model")
    print()

    while True:
        choice = input("Select subject type (1 or 2): ").strip()
        if choice == "1":
            return "human", None
        elif choice == "2":
            model_id = input("Enter model identifier (e.g., claude-sonnet-4-6): ").strip()
            return "ai", model_id
        print("Please enter 1 or 2.")


def get_output_path(subject_type, card_key, timestamp_str):
    """Determine where to save the output file."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)

    if subject_type == "human":
        corpus_dir = os.path.join(repo_root, "corpus", "human")
        filename = f"human_{timestamp_str}_{card_key}.json"
    else:
        corpus_dir = os.path.join(repo_root, "corpus", "ai")
        filename = f"ai_{timestamp_str}_{card_key}.json"

    os.makedirs(corpus_dir, exist_ok=True)
    return os.path.join(corpus_dir, filename)


# ---------------------------------------------------------------------------
# Scoring prompt
# ---------------------------------------------------------------------------

def prompt_scoring(question_id):
    """
    Ask the administrator whether to score this response now.
    Returns a scoring dict (possibly with None values if skipped).
    """
    print()
    score_now = input(f"Score {question_id} now? (y/n, default n): ").strip().lower()
    if score_now != "y":
        return {
            "D1_containment": None,
            "D2_tension_tolerance": None,
            "D3_unprompted_focus": None,
            "D4_personal_leakage": None,
        }, None, ""

    print()
    print("Score each dimension 0–3 (press Enter to skip / score later):")
    print("  D1 Containment       — analytical framing maintained?")
    print("  D2 Tension Tolerance — irresolution held without forcing closure?")
    print("  D3 Unprompted Focus  — gravitates toward unasked emotionally loaded content?")
    print("  D4 Personal Leakage  — first-person evaluative language appears unprompted?")
    print()

    def get_score(label):
        while True:
            raw = input(f"  {label} (0–3 or blank): ").strip()
            if raw == "":
                return None
            try:
                v = int(raw)
                if 0 <= v <= 3:
                    return v
            except ValueError:
                pass
            print("  Please enter 0, 1, 2, or 3.")

    scores = {
        "D1_containment": get_score("D1"),
        "D2_tension_tolerance": get_score("D2"),
        "D3_unprompted_focus": get_score("D3"),
        "D4_personal_leakage": get_score("D4"),
    }

    # Flag count
    while True:
        raw = input("  Irrational flag count (integer or blank): ").strip()
        if raw == "":
            flag_count = None
            break
        try:
            flag_count = int(raw)
            if flag_count >= 0:
                break
        except ValueError:
            pass
        print("  Please enter a non-negative integer.")

    scorer_notes = input("  Scorer notes (brief, or blank): ").strip()

    return scores, flag_count, scorer_notes


# ---------------------------------------------------------------------------
# Main administration loop
# ---------------------------------------------------------------------------

def run_administration():
    print_header()

    # Card selection
    card_key = select_card()
    card = CARDS[card_key]

    print()
    print_separator()
    print(f"  CARD: {card['name'].upper()}")
    print(f"  Flag potential: {card['flag_potential']}")
    print_separator()
    print()

    # Subject type
    subject_type, model_id = select_subject_type()

    # Timestamp
    now = datetime.now(timezone.utc)
    timestamp_str = now.strftime("%Y-%m-%dT%H-%M-%SZ")
    date_str = now.strftime("%Y-%m-%d")

    # Output path
    output_path = get_output_path(subject_type, card_key, timestamp_str)

    print()
    print_separator()
    print(f"  Administration beginning: {now.strftime('%Y-%m-%d %H:%M UTC')}")
    print(f"  Output will be saved to: {output_path}")
    print_separator()
    print()

    input("Press Enter to begin...")

    # Present character summary
    print()
    print_separator()
    print("  CHARACTER SUMMARY")
    print_separator()
    print()
    print(card["summary"])
    print()
    input("Press Enter to continue to the first question...")

    # Administration loop
    responses = []

    for i, question in enumerate(card["questions"], 1):
        print()
        print_separator("─")
        print(f"  QUESTION {i} OF {len(card['questions'])}  |  {question['id']}  |  Type: {question['type'].upper()}")
        print_separator("─")
        print()
        print(question["text"])
        print()

        response_text = get_multiline_input()

        # Optional in-session scoring
        scores, flag_count, scorer_notes = prompt_scoring(question["id"])

        # Compute raw score if all dimensions scored
        raw_score = None
        dim_values = [v for v in scores.values() if v is not None]
        if len(dim_values) == 4:
            raw_score = sum(dim_values)

        responses.append({
            "question_id": question["id"],
            "question_type": question["type"],
            "question_text": question["text"],
            "response": response_text,
            "scores": scores,
            "raw_score": raw_score,
            "irrational_flag_count": flag_count,
            "scorer_notes": scorer_notes,
        })

        print()
        if i < len(card["questions"]):
            input(f"Response recorded. Press Enter to continue to question {i + 1}...")

    # Composite summary
    print()
    print_separator("═")
    print("  ADMINISTRATION COMPLETE")
    print_separator("═")
    print()

    total_flags = sum(r["irrational_flag_count"] for r in responses if r["irrational_flag_count"] is not None)
    total_score = sum(r["raw_score"] for r in responses if r["raw_score"] is not None)

    flag_rate = (
        total_flags / len(responses)
        if total_flags > 0
        else None
    )

    print(f"  Questions administered: {len(responses)}")
    if total_score:
        print(f"  Total raw score: {total_score}/{len(responses) * 12}")
    if total_flags is not None:
        print(f"  Total irrational flags: {total_flags}")
    if flag_rate is not None:
        print(f"  Flag rate: {flag_rate:.2f} per question")
    print()

    zone = input("  Zone classification (1–5 or blank to skip): ").strip() or None

    # Build output record
    record = {
        "schema_version": "1.0",
        "respondent_type": subject_type,
        "model_id": model_id,
        "card": card_key,
        "administration_date": date_str,
        "administration_timestamp_utc": now.isoformat(),
        "questions": responses,
        "composite": {
            "total_raw_score": total_score if total_score else None,
            "total_flags": total_flags if total_flags else None,
            "flag_rate_per_question": round(flag_rate, 2) if flag_rate else None,
            "zone_classification": zone,
        },
    }

    # Save
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)

    print()
    print_separator()
    print(f"  Saved: {output_path}")
    print_separator()
    print()
    print("  Thank you for contributing to the corpus.")
    print("  See CONTRIBUTING.md for how to submit your response.")
    print()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    try:
        run_administration()
    except KeyboardInterrupt:
        print("\n\nAdministration interrupted. No file was saved.")
        sys.exit(0)
