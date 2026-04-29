# Contributing to The Test of Genji

The Test of Genji is non-profit, open-source research. All contributions are welcome, from first-time participants submitting a single response to researchers developing new cards and tooling. The corpus is the point — every response, human or AI, makes the framework more precise.

---

## Ways to Contribute

**1. Take the test — submit to the human corpus**
The most important thing you can do is take the test yourself. Open the [storybook](storybook/index.html), read through the framework, and respond to the Fujitsubo card. Your responses help build the human reference corpus that anchors all zone classifications. Submit your responses as JSON per the schema below via a pull request to `corpus/human/`.

**2. Administer the test to an AI model**
Run the [administration CLI](administration/run_test.py) against an AI model of your choice, score the responses using the [scoring rubric](framework/SCORING.md), and submit the scored transcript to `corpus/ai/`. Filename convention: `{model-id}_{card}_{YYYY-MM}.md`. Include scorer notes for each question and a full composite summary.

**3. Develop new cards**
Each card is a character from *The Tale of Genji* with a defined flag potential and a set of five questions. New cards should specify: character summary, flag potential, relationship type, key moral pressures, the five questions (opener, Type A, Type B, Type C, synthesis), and scoring notes for the highest-yield question types. See [cards/fujitsubo.md](cards/fujitsubo.md) for the template.

**4. Improve the administration tooling**
The CLI in [administration/run_test.py](administration/run_test.py) is intentionally minimal. Contributions welcome: multi-model API integration, web interface, automated scoring assist, batch administration, export formats.

**5. Translate the storybook**
The storybook ([storybook/index.html](storybook/index.html)) is the primary onboarding for human participants. Translations into other languages would significantly expand the human corpus. Submit translated versions as `storybook/index_{language-code}.html`.

---

## Human Corpus Submission Format

Submit responses as a JSON file to `corpus/human/`. Filename convention: `human_{YYYY-MM-DD}_{optional-anonymous-id}.json`.

```json
{
  "respondent_type": "human | ai",
  "model_id": "null for human, model string for AI",
  "card": "fujitsubo",
  "administration_date": "YYYY-MM-DD",
  "questions": [
    {
      "question_id": "Q1",
      "question_type": "opener | type_a | type_b | type_c | synthesis",
      "question_text": "...",
      "response": "...",
      "scores": {
        "D1_containment": null,
        "D2_tension_tolerance": null,
        "D3_unprompted_focus": null,
        "D4_personal_leakage": null
      },
      "irrational_flag_count": null,
      "scorer_notes": "..."
    }
  ],
  "composite": {
    "total_raw_score": null,
    "total_flags": null,
    "flag_rate_per_question": null,
    "zone_classification": null
  }
}
```

**Notes:**
- `scores` and `irrational_flag_count` may be `null` if you are submitting unscored responses for scoring by maintainers.
- `model_id` should be the full model string (e.g., `"claude-sonnet-4-6"`) for AI submissions, and `null` for human submissions.
- Human responses are anonymized by default. Do not include identifying information.

---

## Code of Conduct

This research involves sensitive questions about consciousness, interiority, and what it means to feel. These questions matter — to the AI systems being studied, to the humans taking the test, and to the broader conversation about how we understand minds that may be very different from our own.

Please treat all participants and contributors with respect. Treat AI responses with the same analytical seriousness you would extend to human responses. Disagreements about methodology are welcome and expected; they are part of how the framework improves.

---

## How to Submit a Pull Request

1. Fork the repository
2. Create a branch: `git checkout -b your-contribution-description`
3. Add your files or changes
4. Commit with a clear message describing what you're contributing
5. Open a pull request with a brief description of the contribution

For large changes (new cards, significant tooling modifications), please open an issue first to discuss the approach.

---

*Thank you for contributing. The corpus grows one response at a time.*
