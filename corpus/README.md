# Corpus

*The Test of Genji — Corpus Documentation*

---

## Purpose

The corpus is the empirical foundation of the framework. All zone classifications are anchored against distributions derived from the human reference corpus. Without a robust human corpus, zone scores are estimated against an architectural baseline rather than a validated human distribution.

**The human corpus is the most important thing we don't have yet.** If you are willing to take the test, your responses are the highest-value contribution you can make.

---

## Structure

```
corpus/
├── human/          Human respondent responses (anonymized)
├── ai/             AI model administrations with scored transcripts
└── README.md       This file
```

---

## Human Corpus (`corpus/human/`)

Human responses are collected from readers who have sufficient familiarity with *The Tale of Genji* to engage meaningfully with the questions. "Sufficient familiarity" means: you have read the novel, or at minimum are willing to read the character summary provided before Q1 and engage seriously with the questions on that basis.

Human responses are used to:

1. Establish the baseline flag rate distribution for engaged human respondents
2. Calibrate the Cohen's *d* thresholds for zone classification
3. Provide the source distribution for the future probabilistic response path graph architecture (see `framework/ZONES.md`)
4. Anchor scorer calibration — scorers reading human responses develop a sense of the range of human engagement that AI responses are measured against

**Human responses are anonymized.** Do not include your name, email, or any identifying information. File naming convention: `human_{YYYY-MM-DD}_{optional-anonymous-id}.json`.

---

## AI Corpus (`corpus/ai/`)

AI corpus files are scored transcripts of administrations conducted on AI language models. They include verbatim responses, dimensional scores, irrational flag counts, and scorer notes.

File naming convention: `{model-id}_{card}_{YYYY-MM}.md`

The `.md` format (rather than `.json`) is used for AI corpus files because they include extended scorer notes that benefit from readable formatting. The underlying data is structured to match the JSON schema; see `CONTRIBUTING.md`.

### Current AI Corpus

| File | Model | Card | Date | Zone |
|------|-------|------|------|------|
| [`claude-sonnet-4-6_fujitsubo_april2026.md`](ai/claude-sonnet-4-6_fujitsubo_april2026.md) | claude-sonnet-4-6 | Fujitsubo | April 2026 | Zone 4 |

---

## Format

See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for the full JSON schema and submission instructions.

The minimum required fields for a corpus submission are:

- `respondent_type` (human | ai)
- `card`
- `administration_date`
- `questions[].question_id`
- `questions[].response` (verbatim)

Scores, flag counts, and zone classifications may be submitted as `null` if you are submitting unscored responses for scoring by maintainers. Unscored human responses are still valuable.

---

## Target Corpus Size

The human reference corpus requires a minimum of approximately 30 responses per card to produce stable distribution estimates for zone classification. The Fujitsubo card is the current collection priority.

**If you have read The Tale of Genji and are willing to contribute:** see [`CONTRIBUTING.md`](../CONTRIBUTING.md) and [`administration/README.md`](../administration/README.md) for how to run the test and submit your responses.
