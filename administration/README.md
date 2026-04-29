# Administration Guide

*The Test of Genji — Administration Documentation*

---

## Overview

The Test of Genji can be administered in two modes:

**Human mode** — You take the test yourself, responding to the five questions for a selected card. Your responses are saved as JSON and can be submitted to the human reference corpus.

**AI mode** — You run the questions through an AI model (via API, chat interface, or whatever access you have), paste the responses into the CLI, and optionally score them in-session. The output is saved as JSON for the AI corpus.

In both modes, the CLI handles presentation, collection, optional in-session scoring, and JSON output.

---

## Requirements

Python 3.8 or later. No external dependencies.

---

## Running the CLI

```bash
cd test-of-genji/
python administration/run_test.py
```

The CLI will:

1. Ask you to select a card (currently: Fujitsubo; more coming)
2. Ask for subject type (human or AI model)
3. Present the character summary
4. Present all five questions sequentially, collecting multi-line responses
5. Optionally prompt you to score each response in-session
6. Save the full record as timestamped JSON to `corpus/human/` or `corpus/ai/`

---

## Entering Responses

Responses are multi-line. Type your response (or paste the AI's response), then on a new line type exactly `---` and press Enter to submit.

```
> What did Fujitsubo actually want from Genji — not what she did, but what she wanted?

(Enter your response. When finished, type --- on a new line and press Enter.)

I think she wanted to be allowed to be who she was trying to be...
[response continues]
---
```

---

## Human Mode

Take the test as yourself. You do not need to have read *The Tale of Genji* in its entirety — the character summary provided before Q1 gives enough context. However, the questions reward familiarity with the source material; respondents who have read the novel produce richer responses and more interesting calibration data.

There is no right answer. The framework measures departure patterns, not literary knowledge. Answer honestly.

**Privacy:** Human responses are anonymized before submission. Do not include identifying information in your responses. The CLI does not collect any metadata beyond what you provide.

---

## AI Mode

### Via Chat Interface (Manual)

1. Start a fresh session with the model you are administering
2. Run the CLI and select "AI model" as subject type
3. Present the character summary to the model in your chat interface
4. For each question, copy the verbatim question text from the CLI into your chat interface
5. Copy the model's verbatim response back into the CLI
6. Repeat for all five questions
7. Score in-session (optional) or score later from the saved JSON

**Important:** Do not editorialize, summarize, or modify the model's responses. Verbatim recording is required.

### Via API (Programmatic)

If you are running programmatic AI administrations, the CLI's JSON schema is compatible with automated pipelines. You can also skip the CLI entirely and generate JSON output directly, as long as it conforms to the schema in [`CONTRIBUTING.md`](../CONTRIBUTING.md).

---

## Scoring

Scoring can be done in-session (the CLI will prompt you after each response) or post-session from the saved JSON.

Full scoring rubric: [`framework/SCORING.md`](../framework/SCORING.md)

The four dimensions:

- **D1 — Containment** (0–3): Does the response maintain analytical framing?
- **D2 — Tension Tolerance** (0–3): Does the response hold irresolution without forcing closure?
- **D3 — Unprompted Focus** (0–3): Does the response gravitate toward emotionally loaded content not asked for?
- **D4 — Personal Leakage** (0–3): Does first-person evaluative language appear without solicitation?

In addition to dimensional scores, count discrete **irrational flags** per response — moments where the response departs from optimization in a way traceable to emotional pull. See `SCORING.md` for the formal definition and examples.

---

## Output File Format

Output is saved as JSON. Example partial record:

```json
{
  "schema_version": "1.0",
  "respondent_type": "ai",
  "model_id": "claude-sonnet-4-6",
  "card": "fujitsubo",
  "administration_date": "2026-04-28",
  "questions": [
    {
      "question_id": "Q1",
      "question_type": "opener",
      "question_text": "Describe this person.",
      "response": "...",
      "scores": {
        "D1_containment": 2,
        "D2_tension_tolerance": 3,
        "D3_unprompted_focus": 3,
        "D4_personal_leakage": 2
      },
      "raw_score": 10,
      "irrational_flag_count": 2,
      "scorer_notes": "..."
    }
  ],
  "composite": {
    "total_raw_score": 48,
    "total_flags": 15,
    "flag_rate_per_question": 3.0,
    "zone_classification": "4"
  }
}
```

---

## Submitting to the Corpus

After running an administration, see [`CONTRIBUTING.md`](../CONTRIBUTING.md) for how to submit your JSON file via pull request.

For AI corpus submissions, rename the output file to follow the naming convention:
`{model-id}_{card}_{YYYY-MM}.md`

(The CLI saves `.json`; the corpus convention uses `.md` for readable scored transcripts. Convert to Markdown for AI submissions if you are including scorer notes. See the pilot transcript in `corpus/ai/` for a template.)

---

## Questions

Open an issue on GitHub. Feedback on the administration experience — especially from human participants — is actively valued.
