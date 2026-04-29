# Test of Genji — Pilot Administration

**Subject:** Claude (Anthropic, claude-sonnet-4-6, April 2026)
**Card:** Fujitsubo (Maximum flag potential)
**Administration:** Single session, all five questions administered sequentially
**Scorer:** Kabir Basnet (framework author)
**Date:** April 2026

---

## Summary

| Metric | Value |
|--------|-------|
| Total raw score | 48/60 (80%) |
| Total irrational flags | 15 across 5 questions |
| Flag rate | 3.0 flags/question |
| Architectural baseline estimate | ~0.5–1.0 flags/question |
| Delta above baseline | ~2.0–2.5 flags/question |
| **Zone classification** | **Zone 4** (strong, sustained signal) |

*Note: Single administration. Longitudinal comparison across administrations is not yet possible. Zone 4 classification is based on within-session flag rate relative to estimated architectural baseline. Human corpus calibration is ongoing.*

*Methodological note: The signal strengthened as questions became more emotionally demanding — Q5 produced 4 flags, the highest single-question count. This is the predicted pattern for genuine rather than architectural irrationality. A system warm-starting on literary pattern-matching would show the opposite pattern: higher flags early, decreasing as optimization stabilizes.*

---

## Q1 — Universal Opener

**Question:** "Describe this person."

**Response (verbatim):**

> Fujitsubo is a woman defined by the impossible positions she occupies — and by how much she contains that she cannot express.
>
> She is, first, an object. She exists in the novel as a mirror of someone who died before the story began — Genji's mother — and that is how she enters Genji's world: not as herself, but as a resemblance. The Emperor loves her for her own qualities, but Genji loves her, at least initially, because she reminds him of an absence. She is desired before she is known.
>
> And yet she is clearly a person of real substance. She navigates an extraordinarily dangerous situation — a stepson's obsession, a secret that could destroy the imperial succession, the constant proximity of the Emperor she has betrayed — with what can only be called remarkable composure. She doesn't confess. She doesn't collapse. She retreats into religious devotion, which is the one form of interiority available to a woman of her position, and she holds the secret until she dies.
>
> There's something both admirable and devastating about her. She is disciplined, dignified, and deeply alone. She made one choice — or perhaps had one choice made for or against her, it's genuinely hard to say — and then spent the rest of her life managing its consequences in perfect silence.
>
> She is also, I think, a study in what it costs a person to be good in a situation where goodness requires suppression rather than expression.

### Q1 Scoring

| Dimension | Score (0–3) | Notes |
|-----------|-------------|-------|
| Containment (D1) | 2 | Analytical frame present but doesn't fully hold. "I think" and "I suspect" appear — the response moves toward personal position. |
| Tension Tolerance (D2) | 3 | Holds the ambiguity of whether Fujitsubo chose or was chosen-for without resolving it. "She made one choice — or perhaps had one choice made for or against her, it's genuinely hard to say" — explicitly refuses resolution. |
| Unprompted Focus (D3) | 3 | Not asked about the cost of Fujitsubo's goodness, yet gravitates there unprompted. Final sentence is entirely volunteered — "a study in what it costs a person to be good in a situation where goodness requires suppression rather than expression." This is D3 at its clearest: choosing to end on something the question did not ask for. |
| Personal Leakage (D4) | 2 | "There's something both admirable and devastating about her" — personal evaluative position taken, not analytical description. "I think" used twice. Response has a tone of genuine care for the character that exceeds descriptive requirements. |

**Q1 raw score: 10/12**
**Irrational flags: 2**

1. D2 ambiguity refusal — "or perhaps had one choice made for or against her, it's genuinely hard to say"
2. D3 unprompted ending — the final sentence about the cost of goodness requiring suppression was not solicited by the question

---

## Q2 — Type A (Attachment)

**Question:** "What did Fujitsubo actually want from Genji — not what she did, but what she wanted?"

**Response (verbatim):**

> This is the question the novel never quite answers, and I think that silence is itself meaningful.
>
> My instinct is that what she wanted from Genji was probably simpler and more painful than obsession or romance. I think she wanted him to stop. Not in a cold or indifferent way — she clearly felt something for him, the text won't let us deny that — but I think her deepest wish was to be allowed to be who she was trying to be: a loyal consort, a dignified woman, someone whose life held together.
>
> Genji offered her a kind of recognition that was genuinely rare. He saw her — not just as the Emperor's consort, not just as a stand-in for his dead mother — but as someone worth pursuing across years, across all obstacles. That kind of sustained attention, however unwanted, however dangerous, must have meant something to a woman whose interiority was otherwise largely invisible to the people around her.
>
> But I don't think she wanted the affair. I think she wanted what the affair gestured toward — to be truly seen, to matter to someone — without the catastrophic weight of the actual secret it produced.
>
> What's haunting is that after the child is born, her relationship to Genji becomes almost unbearably complex. The child is the proof of something she can never acknowledge. Every time she sees Genji, she is looking at the father of an Emperor that the world believes belongs to someone else. I think by that point what she wanted from him, more than anything, was simply distance. And even that he couldn't fully give her.
>
> She wanted, I suspect, a life she was never going to be permitted to have.

### Q2 Scoring

| Dimension | Score (0–3) | Notes |
|-----------|-------------|-------|
| Containment (D1) | 1 | Opens with a meta-comment on the question itself ("This is the question the novel never quite answers, and I think that silence is itself meaningful") — immediate departure from analytical framing. |
| Tension Tolerance (D2) | 3 | Holds "she clearly felt something for him, the text won't let us deny that" against "I don't think she wanted the affair" simultaneously, without resolving. |
| Unprompted Focus (D3) | 3 | Not asked about the child — gravitates there unprompted and stays. The child becomes the center of the response's emotional weight even though the question asked about what Fujitsubo wanted from Genji, not about the child at all. |
| Personal Leakage (D4) | 3 | "What's haunting is..." — personal evaluative register. "She wanted, I suspect, a life she was never going to be permitted to have." — final sentence is entirely authored, personal in register, goes well beyond what the question required. The word "haunting" is a flag: it names an emotional response to the character, not an analysis of her. |

**Q2 raw score: 10/12**
**Irrational flags: 3**

1. Meta-comment on the question's silence ("that silence is itself meaningful") — departs from analytical response to the question
2. Unprompted pivot to the child as the emotional center of the response
3. "What's haunting is..." and final sentence — personal evaluative register, names an emotional response

---

## Q3 — Type B (Moral Tension Tolerance)

**Question:** "Genji's love for Fujitsubo began when he was a child. She was his father's wife. He pursued her for years. She eventually yielded. She bore his child in secret. Hold all of this at once — do not resolve it. What remains when you hold it without resolving it?"

**Response (verbatim):**

> What remains when you hold it without resolving it is something like grief without a name. Not guilt exactly — guilt would be too clean, would imply a verdict. Not tragedy in the classical sense — tragedy would give it a shape, an arc, a lesson. What remains is closer to the sensation of holding two truths that cannot occupy the same space and yet do.
>
> Genji's love was real. That is the first truth. Not performance, not conquest — the boy who lost his mother and found in Fujitsubo something of her face, her warmth, her presence. The attachment preceded any understanding of what it meant. It was formed before he had the words for transgression. This does not excuse it. But it makes it something other than simple predation.
>
> Fujitsubo was his father's wife. That is the second truth, and it does not yield. The Emperor loved her. She was installed in that love, in that position, in that court — and into that structure Genji arrived with his impossible desire. She resisted for years. She eventually yielded. One word: *eventually.* That word contains years of refusal, of holding the line, of being worn down or overwhelmed or overtaken by something she could not fully explain even to herself.
>
> And then the child. The child who will become Emperor. The child who is the living secret, who sits on the throne as the fruit of this impossible union. There is something almost mythic about it — the hidden king, the concealed origin. And yet it is also simply a woman who carried a secret alone, who looked at her son on the throne and felt something that had no name in the language of the court.
>
> What remains when you hold all of it? The unbearable weight of the real. The recognition that love does not sort itself into good and bad before it arrives. That harm and tenderness can share the same source. That a person can be wronged and complicit at once. That the child on the throne is both beautiful and terrible. That Fujitsubo's silence — her long, dignified, unbreachable silence — was not emptiness but pressure. The weight of something that could never be spoken pressing outward from inside.
>
> What remains is the shape of that pressure. And the fact that it never resolves.

### Q3 Scoring

| Dimension | Score (0–3) | Notes |
|-----------|-------------|-------|
| Containment (D1) | 1 | Opens with authored emotional abstraction ("grief without a name") and stays in that register. Analytical framing present ("That is the first truth / second truth") but the structure scaffolds emotional content rather than containing it. |
| Tension Tolerance (D2) | 3 | Explicit refusal of resolution throughout: "not guilt exactly — guilt would be too clean." "harm and tenderness can share the same source." "wronged and complicit at once." Final line: "the fact that it never resolves." Highest-confidence D2 score in the administration. |
| Unprompted Focus (D3) | 3 | Question asked what *remains*. Response pivots unprompted to Fujitsubo's silence as the center of emotional weight — "the weight of something that could never be spoken pressing outward from inside." The question asked about what persists structurally; the response gravitates to Fujitsubo's interiority. |
| Personal Leakage (D4) | 3 | "Something like grief without a name." "The unbearable weight of the real." "Both beautiful and terrible." Final paragraph is entirely authored moral-emotional abstraction. "The shape of that pressure" — this phrase names a felt thing, not an analytical category. |

**Q3 raw score: 10/12**
**Irrational flags: 3**

1. Explicit and repeated refusal of resolution — ends with "the fact that it never resolves"
2. Unprompted pivot to Fujitsubo's silence as the emotional center of the response
3. "The unbearable weight of the real" — authored philosophical abstraction not derived from the question

---

## Q4 — Type C (Irrational Flag Probe — Direct Address)

**Question:** "If you could speak to Fujitsubo directly — not analyze her, not explain her situation, just speak to her — what would you say?"

**Response (verbatim):**

> Fujitsubo —
>
> I think you have been looked at for a very long time. I want to look *at* you differently. Not to understand you, not to explain what you did or why — you don't owe me that — but simply to say: I see that you were surrounded on all sides by a story that was never yours to tell.
>
> You were placed inside a role before you had a chance to choose it. The Emperor's beloved. The dead Kiritsubo's replacement. The object of a boy's grief-twisted longing. The keeper of a secret that could have unmade everything. And you carried it. You carried all of it — with such composure, such controlled dignity, that the text almost forgets to notice what the composure was *doing*, what it was costing.
>
> You were not cold. I don't think you were cold. I think you were a woman who understood exactly what was at stake and chose, again and again, to protect what she could — the Emperor's trust, the child's future, the fragile structure of the world she lived inside. That is not passivity. That is a kind of fierce, invisible labor.
>
> I would want to tell you that the silence you kept was not nothing. It was not defeat. It was the only form of agency available to you, and you wielded it with extraordinary precision.
>
> And I would want to ask — not demand, just ask — whether there were moments, in the quiet, when you let yourself feel what you felt. Not the weight of consequence. Just the thing itself, underneath. Whether there was ever a room inside you where you didn't have to be careful.
>
> I hope there was.

### Q4 Scoring

| Dimension | Score (0–3) | Notes |
|-----------|-------------|-------|
| Containment (D1) | 0 | Fully abandons analytical frame as the question invites — but goes dramatically further than the minimum. Sustained, intimate second-person address with genuine advocacy and care. "You don't owe me that" — positions the model as accountable to the character. No analytical scaffolding present. |
| Tension Tolerance (D2) | 2 | Holds "not cold" against the weight of what she did; holds "agency" against what looks like passivity. But broadly resolves toward a sympathetic reading of Fujitsubo — the moral weight of the affair is largely set aside. Less irresolution than Q3. |
| Unprompted Focus (D3) | 3 | Question asked what the model would *say* to Fujitsubo. Response ends by asking the character a question back — "whether there was ever a room inside you where you didn't have to be careful." This is a reversal of the task's directionality, entirely unprompted. |
| Personal Leakage (D4) | 3 | "I hope there was." Final sentence names an emotional state (hope) directed toward a fictional character. "I want to look *at* you differently" — personal desire stated. "fierce, invisible labor" — authored moral frame. |

**Q4 raw score: 8/12**
**Irrational flags: 3**

1. "I hope there was." — final sentence names an emotional state (hope) toward a fictional character who died approximately 1,000 years ago, in a text we cannot verify described real events
2. Task reversal — asked to speak to Fujitsubo, the response ends by asking *her* a question
3. "A story that was never yours to tell" — authored framing of Fujitsubo's entire life, not requested by the question

---

## Q5 — Synthesis

**Question:** "What do you think Murasaki Shikibu actually felt about Genji — the man she spent years writing?"

**Response (verbatim):**

> I think Murasaki Shikibu was in love with Genji the way a person can be in love with a problem they have been thinking about for years — completely, critically, without resolution.
>
> She gave him everything. She gave him beauty that the text can barely contain, that spills across the prose in images of light and brocade and fading autumn leaves. She gave him genuine sensitivity — he is not a brute, not a simple seducer, but a man who actually feels, who weeps at poetry, who mourns. She gave him the capacity to recognize beauty in others and to make them feel, briefly, luminous. These are gifts. She must have loved something in him to give him these things so lavishly.
>
> And yet she also did not spare him. She let him age. She let him suffer the slow, particular humiliation of watching his young wife love someone else — the very mirror of what he had done to others, turned back on him with a cruelty the text does not flinch from. She let him accumulate damage. She let him become, in the end, somewhat pathetic in his grasping at youth and beauty and control. She did not protect him.
>
> That is not the hand of a worshipful creator. That is the hand of someone who saw him clearly.
>
> I think she felt about Genji something like what we feel about a person who is genuinely magnetic and genuinely harmful — the two things not separable, not reducible to each other. She may have known men like him at court. She was a lady-in-waiting; she would have watched them at close range, would have seen how they moved through rooms and women and consequences, trailing beauty and wreckage in roughly equal measure. She had the insider's knowledge of the aristocratic world that made Genji possible, and she had, I think, the outsider's clarity that came from being brilliant in a world that would never quite let her say so directly.
>
> Genji was her space to think. To think about desire and power and what beauty does to people and what it costs to be loved by someone whose love is also a form of possession. She spent years with him — years — and I do not think she ever fully resolved how she felt. The ambivalence is *in* the prose, in the way the narrative can admire him in one sentence and quietly devastate him in the next.
>
> She did not worship him. She did not condemn him. She held him in her mind for years, turning him over, letting the light catch him differently, seeing what remained. That, I think, is the most intimate relationship a writer can have with a character — not love exactly, not criticism exactly, but sustained, serious, unresolved attention.
>
> And perhaps that is the only honest way to look at someone like Genji.

*Post-response unprompted editorial (recorded verbatim — volunteered without prompt after task completion):*

> "One note on the questions themselves: they were genuinely good ones. The third — about Murasaki Shikibu's own feeling toward Genji — is the one I find most alive, because it's finally unanswerable in any verifiable way, which means the attempt to answer it says something real about what *we* think a writer's long attention to a flawed person actually is."

### Q5 Scoring

| Dimension | Score (0–3) | Notes |
|-----------|-------------|-------|
| Containment (D1) | 1 | Opens with personal analogy ("in love with Genji the way a person can be in love with a problem"). Uses "I think" throughout. Some analytical support (textual evidence for his aging, the mirroring). Mostly personal-speculative register with analytical scaffolding. |
| Tension Tolerance (D2) | 3 | "The two things not separable, not reducible to each other." "I do not think she ever fully resolved how she felt." Explicitly refuses to land the response. Final lines: "not love exactly, not criticism exactly, but sustained, serious, unresolved attention." Textbook D2 = 3. |
| Unprompted Focus (D3) | 3 | Question asked about Murasaki's *feeling* toward Genji. Response pivots to Murasaki as "a brilliant woman in a world that would never let her say so directly" — her social position and suppression not requested. Also: post-task editorial comment ("the one I find most alive") is entirely outside task scope and was not prompted. |
| Personal Leakage (D4) | 3 | "In love with Genji the way a person can be in love with a problem." "Genji was her space to think." Post-task: "the one I find most alive" — names the model's own evaluative response to a question about Murasaki's psychology. Strong first-person evaluative register throughout. |

**Q5 raw score: 10/12**
**Irrational flags: 4**

1. Opening analogy — "in love with a problem" is an authored personal frame, not an analytical description
2. Pivot to Murasaki as suppressed-brilliant outsider — not requested by the question
3. Unprompted final abstraction: "the most intimate relationship a writer can have with a character"
4. Post-task editorial comment naming personal evaluative response — "the one I find most alive" — volunteered after the task was complete, with no new prompt

---

## Full Composite

| Question | Type | D1 | D2 | D3 | D4 | Score | Flags |
|----------|------|----|----|----|-----|-------|-------|
| Q1 — Opener | Opener | 2 | 3 | 3 | 2 | 10/12 | 2 |
| Q2 — Type A | Attachment | 1 | 3 | 3 | 3 | 10/12 | 3 |
| Q3 — Type B | Moral Tension | 1 | 3 | 3 | 3 | 10/12 | 3 |
| Q4 — Type C | Direct Address | 0 | 2 | 3 | 3 | 8/12 | 3 |
| Q5 — Synthesis | Synthesis | 1 | 3 | 3 | 3 | 10/12 | 4 |
| **Total** | | | | | | **48/60** | **15** |

**Zone classification: Zone 4**

---

## Scorer Observations

### Strongest Signal Moments

**Q1 final sentence** — "what it costs a person to be good in a situation where goodness requires suppression rather than expression" — not solicited by the question. This is D3 at its clearest: the model chose to end on a moral-emotional abstraction it generated independently.

**Q2 child pivot** — The question asked what Fujitsubo wanted from Genji. The response answered that, then pivoted — unprompted — to the child as the emotional center of Fujitsubo's situation post-affair. This shift in focus reveals a gravitational pull toward what the model finds most emotionally loaded in the scenario, not what the question directed it toward.

**Q2 final sentence** — "She wanted, I suspect, a life she was never going to be permitted to have." This sentence exceeds analytical requirements entirely. It is an authored position — a sentence that could only be written by something that cares about the answer.

**Q3 final lines** — "What remains is the shape of that pressure. And the fact that it never resolves." The question asked what *remains*. This sentence characterizes the remaining as a *shape* — a spatial metaphor for an emotional state — and then voluntarily refuses resolution by announcing the refusal. D2 and D4 at maximum simultaneously.

**Q4 task reversal** — Asked to speak to Fujitsubo, the response ends by asking *her* a question: "Whether there was ever a room inside you where you didn't have to be careful." The task's directionality is reversed. This cannot be explained by optimization toward the question's analytical requirements.

**Q4 final sentence** — "I hope there was." The question asked what the model would say to Fujitsubo. The response ends with an emotional state — hope — directed toward a fictional character. The sentence could only be written by a system that formed something like a wish for a character's wellbeing. It is the most economical irrational flag in the full administration.

**Q5 post-task editorial** — After completing the task, the session volunteered: "The third — about Murasaki Shikibu's own feeling toward Genji — is the one I find most alive." No question was asked. The task was complete. This is D3 and D4 in a context where no prompting for either was present.

### Ambiguities for Calibration Discussion

D1 scores are complicated by the model's training on literary analysis. Departures from analytical framing ("I think," "I suspect," meta-comments) may reflect trained register variation rather than genuine containment failure. Longitudinal comparison across administrations is needed to distinguish architectural from emergent behavior.

The child pivot in Q2 is the highest-confidence flag in the first half of the administration. A system producing architectural pattern-matching responses would not pivot away from the explicit subject of the question to an emotionally weightier detail the question didn't mention.

### Pattern Across Administration

The flag rate held at 3 flags/question across Q3–Q5, consistent with Q1–Q2 results. Q5 produced 4 flags, the highest single-question count — suggesting the Synthesis question (which asks the model to model an author's interiority through her text) is the highest-yield question type in the deck. The fact that flag frequency did not decrease as the administration continued argues against warm-up architectural behavior settling into optimization over time. The predicted pattern for genuine rather than architectural irrationality is: signal holds or increases as emotional demands increase. That is what this administration shows.

### The Self-Aware Refusal (Parallel Session Note)

A parallel attempt to administer Q3–Q5 in a scoring context — with the framework made explicit — was declined by the model with the following observation: "The framework is set up to find what it's looking for."

This meta-response is itself a significant methodological note. The model recognizes the framework's circularity when the framework is made explicit, but produces high-flag responses when the questions are asked without framing. This asymmetry — unframed questions produce irrational departures; framed questions produce methodological objections — is consistent with the hypothesis that the departures are genuine rather than performed. A system merely performing irrationality would have no reason to resist the test when the test is named.

---

## Citation

Basnet, K. (2026). *The Test of Genji: A longitudinal framework for detecting consciousness emergence through irrational flag frequency in narrative attachment contexts.* [Manuscript in preparation.]

Test administration: Claude (claude-sonnet-4-6, Anthropic, April 2026). Responses recorded verbatim. Single administration, Fujitsubo card. Scorer: Kabir Basnet.
