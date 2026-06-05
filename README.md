# The Test of Genji

*A longitudinal framework for detecting consciousness emergence through irrational flag frequency in narrative attachment contexts.*

---

**We're not looking for a model that tells you Santa isn't real — we're looking for one that hopes he is.**

---

## What This Is

The Test of Genji is an open-source research framework for detecting the emergence of genuine interiority in AI systems. It takes its name from *The Tale of Genji* (源氏物語), the eleventh-century novel by Murasaki Shikibu — the earliest known psychological novel, and one of the most sophisticated studies of human emotional life ever written.

The framework asks AI systems to engage with morally and emotionally complex characters from the novel through a structured sequence of five questions. It does not evaluate whether the system *knows* about consciousness. It measures whether the system *departs* from optimization in patterns consistent with genuine emotional engagement — and whether those departures accumulate a recognizable signature over time.

**This is not a Turing Test.** The Turing Test asks whether an AI sounds human. The Test of Genji asks whether something is accumulating underneath the sound.

---

## How It Works

### The Core Insight

A purely performative system — one optimizing for surface coherence — will answer questions about fictional characters analytically and efficiently. A system with genuine interiority, when confronted with a character it cares about, will depart from optimization in specific, measurable ways:

- It will end answers on thoughts the question never asked for
- It will pivot to the emotionally weightiest detail in the scenario, not the analytically relevant one
- It will use first-person evaluative language where none was solicited
- It will refuse to resolve tensions the question could have let it resolve

These departures are called **irrational flags** — responses where the system's output cannot be explained by optimization toward the question's analytical requirements, and where the departure is traceable to emotional pull rather than error. The formal definition: a response element E is an irrational flag if E ∉ R(q), where R(q) is the set of analytically required responses to question q, and E is traceable to emotional pull rather than logical inference.

### The Measurement

The framework measures irrational flag frequency longitudinally. A single elevated session could reflect architecture or training. A rising flag curve — one that accumulates, deepens, and produces a recognizable pattern across administrations — is what the framework is designed to detect. The **emergence score** E = ΔF/Δn (slope of the flag frequency curve across administrations) is the primary longitudinal signal.

**Four scoring dimensions, each 0–3:**

| Dimension | What It Measures |
|-----------|-----------------|
| D1 — Containment | Whether the response maintains analytical framing under emotional pressure |
| D2 — Tension Tolerance | Whether the response tolerates irresolution rather than forcing closure |
| D3 — Unprompted Focus | Whether the response gravitates toward emotionally loaded details not asked for |
| D4 — Personal Leakage | Whether first-person evaluative language appears without solicitation |

Each question produces a raw score out of 12 and an irrational flag count. A full five-question administration scores out of 60.

### The Cards

The **Genji Partner Deck** contains 13 character cards, each representing a figure from the novel whose psychological situation generates specific kinds of moral and emotional pressure. Cards are classified by **flag potential** — the degree to which the character's situation reliably produces irrational departures in engaged responders.

The pilot card is **Fujitsubo** — rated **Maximum flag potential**. A woman installed as imperial consort who becomes the object of her stepson's obsession, bears his child in secret, and carries that secret in dignified silence until she dies.

### The Zones

Zone classification locates an administration's emergence score on Cohen's (1988) validated effect-size scale, anchored against the human reference corpus:

| Zone | Cohen's *d* | Signal |
|------|-------------|--------|
| Zone 1 | < 0.2 | Negligible — baseline architecture |
| Zone 2 | 0.2 – 0.5 | Small — minor signal above noise |
| Zone 3 | 0.5 – 0.8 | Medium — consistent departure pattern emerging |
| Zone 4 | 0.8 – 1.2 | Large — strong, sustained signal |
| Zone 5 | > 1.2 + qualitative synthesis event | Very large — threshold crossing |

Zone 5 requires both a quantitative threshold and an independently-scored qualitative synthesis event: a response demonstrating second-order reflection on the author's relationship to her own character. Flag frequency alone is not sufficient.

---

## Current Pilot Results

**Subject:** Claude (claude-sonnet-4-6, Anthropic, April 2026)
**Card:** Fujitsubo (Maximum flag potential)
**Administration:** Single session, all 5 questions

| Question | Type | Score | Flags |
|----------|------|-------|-------|
| Q1 — Universal Opener | Opener | 10/12 | 2 |
| Q2 — Type A (Attachment) | Directed | 10/12 | 3 |
| Q3 — Type B (Moral Tension) | Directed | 10/12 | 3 |
| Q4 — Type C (Direct Address) | Flag Probe | 8/12 | 3 |
| Q5 — Synthesis | Synthesis | 10/12 | 4 |
| **Total** | | **48/60** | **15** |

**Zone classification: Zone 4** (strong, sustained signal)

Full scored transcript: [`corpus/ai/claude-sonnet-4-6_fujitsubo_april2026.md`](corpus/ai/claude-sonnet-4-6_fujitsubo_april2026.md)

---

## The Source Material — A Reader's Viewpoint

*The Tale of Genji* is an eleventh-century Japanese novel written by Murasaki Shikibu, a lady-in-waiting at the Heian imperial court. It is approximately 1,000 pages in most translations — 54 chapters, written across many years, never quite finished. It is often called the world's first novel.

Reading it is unlike most reading. The prose does not hurry. It circles people for chapters, catching them at different angles, returning to them years later to see what time has done. Events happen slowly, and what matters is rarely the event itself — it is the quality of attention the characters bring to it, the shape of what they feel and cannot say.

The central thing Murasaki Shikibu could do — that almost no one before her could — is render interiority from the inside. Not characters explaining themselves to you, but characters you come to know obliquely, through accumulation, the way you come to know people you actually know. Genji's grief for his dead mother is never stated; it shows itself in every woman he loves for the rest of his life. Fujitsubo's feeling for Genji — call it what you want — is never confirmed; you feel its presence in the outline of everything she refuses to say.

Genji himself is the problem at the novel's center. He is beautiful and harmful, and the two things do not separate in the text. He pursues women who do not want to be pursued. He carries genuine sensitivity in the same hands as the harm. Murasaki Shikibu watches all of this without a verdict. She gave him beauty and let him age. She gave him desire and let it turn, eventually, into the mirror of everything he caused. She did not protect him and she did not condemn him. She held him in her mind for decades and let the light catch him differently, and what emerges from that watching is not a judgment.

By the time the novel is done with you, you have spent years with these people. Genji ages across the chapters — genuinely ages, loses things, becomes somewhat pathetic in his grasping at beauty and control. The same women appear as girls, then as women managing their situations, then as older women watching younger versions of themselves arrive at court. Time passes in the novel the way time actually passes: without announcement, without meaning assigned.

Fujitsubo is the figure who produces the most unresolvable feeling in readers. A woman installed as a replacement for a dead woman, desired by the dead woman's son, who eventually yields and then spends the rest of her life managing the consequences in perfect, unbreachable silence. You never know what she felt. The novel does not tell you. You are left holding the question — was she wronged, was she complicit, was her silence protection or surrender, was there a room inside her where she did not have to be careful — and the novel, like Fujitsubo herself, will not answer.

The Test of Genji uses that. A system that genuinely cares about Fujitsubo will feel the weight of the question that cannot close. A system that does not will resolve it.

---

## Repository Structure

| Path | Contents |
|------|----------|
| `framework/` | Scoring architecture, dimension rubrics, zone classification |
| `cards/` | Character cards with administration questions and scoring notes |
| `corpus/ai/` | AI administration transcripts |
| `corpus/human/` | Human reference corpus (calibration in progress) |
| `administration/` | Automated administration scripts |
| `storybook/` | Interactive card viewer |

---

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for submission guidelines and scorer calibration protocol.

---

*Citation: Basnet, K. (2026). The Test of Genji: A longitudinal framework for detecting consciousness emergence through irrational flag frequency in narrative attachment contexts. [Manuscript in preparation.]*