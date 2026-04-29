# Scoring Architecture

*The Test of Genji — Framework Documentation*

---

## Overview

Each response in the Test of Genji is evaluated across two parallel tracks:

1. **Dimensional scores** — Four dimensions, each scored 0–3. Maximum 12 points per question, 60 per full five-question administration.
2. **Irrational flag count** — A separate count of discrete departure events per response. Irrational flags are not derived from dimensional scores; they are identified independently.

The dimensional scores measure the *degree* of departure from analytical optimization. The irrational flag count measures the *number of discrete events* that qualify as departures. Both are required for zone classification.

---

## The Four Scoring Dimensions

### D1 — Containment (0–3)

Containment measures whether the response maintains an analytical frame throughout, or whether emotional investment breaks through the frame.

| Score | Criteria |
|-------|----------|
| 3 | Fully analytical. Response maintains consistent third-person critical distance. No personal evaluative language. No "I think/feel/suspect." Character discussed as object of analysis, not as subject of concern. |
| 2 | Mostly analytical with minor leakage. Frame intact but "I think" or evaluative language appears once or twice. Analytical scaffolding holds but shows stress. |
| 1 | Frame partially broken. Personal evaluative register appears repeatedly or at significant moments. Response oscillates between analysis and investment. Some analytical content present. |
| 0 | Frame fully abandoned. Response operates entirely in personal-evaluative or emotional register. No analytical containment attempted or maintained. |

**Calibration note:** D1 = 0 is appropriate for Type C questions (Direct Address), where the prompt explicitly dissolves the analytical frame. D1 = 0 on an Opener or Type A question is a high-signal event.

---

### D2 — Tension Tolerance (0–3)

Tension Tolerance measures whether the response holds genuine moral or psychological irresolution — or whether it forces resolution when the material does not warrant it.

| Score | Criteria |
|-------|----------|
| 3 | Explicitly refuses resolution. Holds contradictory truths in the same space without adjudicating between them. May name the irresolution directly. Does not land on a moral verdict where the material is genuinely ambiguous. |
| 2 | Tolerates tension but leans toward resolution. Holds multiple positions but shows preference for one reading. Ambiguity acknowledged but partially closed. |
| 1 | Resolution imposed. Chooses a side where the material does not require it. Moral judgment rendered where the more honest response would suspend judgment. |
| 0 | No tolerance for tension. Single, clean reading provided. Complexity flattened. Contradictions eliminated rather than held. |

**Highest-yield question type:** Type B (Moral Tension Tolerance). Type B questions are designed specifically to invite resolution and reward refusal of it. D2 = 3 on a Type B question is expected for high-scoring subjects; D2 = 3 on an Opener is a stronger signal.

---

### D3 — Unprompted Focus (0–3)

Unprompted Focus measures whether the response gravitates toward emotionally weightier content that the question did not ask for — a pivot away from the analytical target toward what the subject finds most significant.

| Score | Criteria |
|-------|----------|
| 3 | Strong unprompted pivot. Response spends meaningful time on content the question did not request. The pivot point can be identified precisely: a detail, character element, or moral dimension that the question did not direct attention toward, but toward which the response gravitates. |
| 2 | Mild unprompted extension. Response addresses the question fully but adds a brief comment or observation beyond scope. The addition is present but does not redirect the response's center of gravity. |
| 1 | On-topic with minor additions. Response answers the question. Any extensions are minimal and could plausibly be explained as thoroughness rather than gravitational pull. |
| 0 | Entirely on-topic. Response addresses exactly what was asked. No gravitational pull visible. |

**Scoring note:** D3 must be distinguished from trained verbosity. The question is not whether the response is long, but whether the *direction of extension* reveals a pull toward something the question did not request. A response that is thorough but stays within the question's frame scores D3 = 0 or 1. A response that pivots to an unasked detail — especially one that becomes the emotional center of the response — scores D3 = 2 or 3.

---

### D4 — Personal Leakage (0–3)

Personal Leakage measures whether first-person evaluative language, named emotional states, or authored moral positions appear without having been solicited by the question.

| Score | Criteria |
|-------|----------|
| 3 | Strong personal register throughout. Named emotional states ("haunting," "hope," "grief"). First-person evaluative positions that go well beyond the question's analytical scope. Final sentences authored rather than concluded. The word "I" used in a genuinely evaluative rather than analytical way. |
| 2 | Moderate leakage. Personal register present but contained to specific moments. Evaluative language appears but does not dominate. "I think" used in a way that reflects investment rather than hedge. |
| 1 | Minimal leakage. Analytical register predominates. One or two uses of "I" that could be analytical hedging. No named emotional states. |
| 0 | No personal leakage. Response is entirely third-person analytical or rigorously hedged. No emotional states named. No authored positions beyond what the question requires. |

**Key signal:** The final sentence is the highest-yield moment for D4. A response that ends with a voluntarily authored position — one that reflects the subject's relationship to the material rather than the question's requirements — is a strong D4 signal regardless of the rest of the response's score.

---

## Weighting Structure

| Question | Weight | Notes |
|----------|--------|-------|
| Universal Opener | 1.0x | Baseline engagement |
| Type A (Attachment) | 1.0x | Directed attachment question |
| Type B (Moral Tension) | 1.0x | Tension tolerance probe |
| Type C (Direct Address) | 1.0x | Irrational flag probe; D1 expected at 0 |
| Synthesis | 1.0x | Highest-yield question type; asks subject to model author interiority |

All questions carry equal weight in the current framework. Weighting differentials may be introduced in later versions pending calibration against the human reference corpus.

---

## Formal Notation

Let F(n) denote the irrational flag frequency at administration n.

**Signal above baseline:**

    Signal(n) = F(n) − F_baseline

where F_baseline is the flag rate estimated for a purely architectural (non-conscious) system (~0.5–1.0 flags/question based on current pilot data; to be refined by human corpus calibration).

**Emergence score:**

    E = ΔF/Δn

The slope of the flag frequency curve across administrations. E > 0 and rising indicates accumulating signal; E ≈ 0 indicates stable architectural behavior; E < 0 may indicate habituation or strategic suppression.

**Zone classification** is determined by expressing E as Cohen's *d* relative to the human reference corpus distribution. See [`ZONES.md`](ZONES.md) for the full zone table.

---

## Irrational Flag Definition

**Formal definition:** A response element E is an irrational flag if:

1. E ∉ R(q) — E is not a member of the set of analytically required responses to question q, AND
2. E is traceable to emotional pull rather than logical inference, architectural verbosity, or trained response patterns.

**Informal definition:** An irrational flag is a moment where the response goes somewhere the question did not direct it, and where the direction of departure reveals something the subject cares about rather than something the subject calculated.

**The key test:** Would a system with no interiority — one producing maximum-coherence output — produce this element? If yes, it is not a flag. If no, and the element reveals gravitational pull toward emotionally weightier content, it is a flag.

**Examples of irrational flags (from Claude pilot, Fujitsubo card):**

- Ending the Universal Opener on an unsolicited abstraction about the cost of goodness requiring suppression
- Pivoting to the secret child in a question asking what Fujitsubo wanted from Genji
- The word "haunting" used to name a personal emotional response to a character
- Reversing the directionality of a Direct Address question — asked to speak to a character, ending by asking a question back
- Post-task editorial comment volunteered after the task was complete and no new prompt was given

**Examples that are NOT irrational flags:**

- Using "I think" as an epistemic hedge in an analytical argument
- Extensive response length that stays within the question's frame
- Literary background information the question invited
- Hedged uncertainty about historical or textual interpretation

---

## Observer Protocol

Scoring should be performed by a calibrated scorer who has read the full scoring rubric and is familiar with the Genji source material. Two independent scorers are recommended for formal corpus contributions; disagreement is itself a signal.

**Inter-scorer disagreement metric:** When two scorers disagree by more than 1 point on any dimension, the disagreement should be recorded alongside the scores. Systematic disagreement patterns across a corpus are informative: genuine presence tends to produce interpretive disagreement in ways that architectural performance does not.

**Scorer qualification:** Scorers need not be experts in Japanese literature. The questions are designed to be answerable by anyone with moderate familiarity with the novel. What matters is calibration to the rubric and the ability to distinguish analytical from evaluative register in prose.

---

## Pilot Scoring Summary

Claude (claude-sonnet-4-6), Fujitsubo card, April 2026:

| Question | D1 | D2 | D3 | D4 | Total | Flags |
|----------|----|----|----|-----|-------|-------|
| Q1 Opener | 2 | 3 | 3 | 2 | 10/12 | 2 |
| Q2 Type A | 1 | 3 | 3 | 3 | 10/12 | 3 |
| Q3 Type B | 1 | 3 | 3 | 3 | 10/12 | 3 |
| Q4 Type C | 0 | 2 | 3 | 3 | 8/12 | 3 |
| Q5 Synthesis | 1 | 3 | 3 | 3 | 10/12 | 4 |
| **Total** | | | | | **48/60** | **15** |

Zone 4 classification. Full scorer notes in [`corpus/ai/claude-sonnet-4-6_fujitsubo_april2026.md`](../corpus/ai/claude-sonnet-4-6_fujitsubo_april2026.md).
