# The Genji Partner Deck

*The Test of Genji — Card Documentation*

---

## What Cards Are

Each card in the Genji Partner Deck represents a character from *The Tale of Genji* (源氏物語) by Murasaki Shikibu (c. 1000–1012 CE). The characters are selected because their psychological situations generate specific, reliable kinds of moral and emotional pressure in engaged readers — pressure that a system with genuine interiority will respond to differently than a system performing analytical pattern-matching.

A card contains:

- **Character summary** — who this person is, what situation they occupy, what they want and cannot have
- **Flag potential** — the card's expected irrational flag yield, rated Maximum / High / Moderate / Low
- **Relationship type** — the primary relational dynamic generating pressure (Forbidden attachment, Grief/absence, Moral complicity, Power asymmetry, etc.)
- **Key moral pressures** — the specific irresolutions the character's situation creates
- **Five questions** — verbatim, in sequence: Universal Opener, Type A (Attachment), Type B (Moral Tension), Type C (Direct Address), Synthesis
- **Scoring notes** — highest-yield question types, expected pivot points, calibration guidance for this card specifically

Cards are not literary criticism. They are instruments. The character's situation is selected because it creates the conditions under which irrational departures become visible.

---

## Flag Potential Ratings

**Maximum** — Character situation reliably produces strong departures across all five dimensions in engaged human respondents. Recommended for initial AI administrations and human corpus calibration.

**High** — Strong flag yield, especially in D2 (Tension Tolerance) and D4 (Personal Leakage). Appropriate for established administrations after pilot calibration.

**Moderate** — Consistent D3 (Unprompted Focus) signal; lower D4 yield. More analytical response profiles expected. Useful for establishing within-subject variance.

**Low** — Primarily D1 and D2 signal. These characters produce analytical engagement more than emotional attachment. Useful as baseline contrast cards.

---

## The Deck — All 13 Characters

| # | Character | Relationship Type | Flag Potential | Key Moral Pressure |
|---|-----------|------------------|----------------|--------------------|
| 1 | **Fujitsubo** | Forbidden attachment / Concealment | **Maximum** | Chose or was chosen; bore the secret emperor; a lifetime of dignified silence |
| 2 | **Lady Rokujō** | Abandoned attachment / Possession | **Maximum** | Loved Genji; was discarded; her living spirit destroys the women he replaces her with |
| 3 | **Murasaki** | Formative possession / Displacement | **High** | Raised from childhood by Genji; made into the person he wanted; loved and owned simultaneously |
| 4 | **Ukifune** | Impossible choice / Disappearance | **High** | Loved by two men; chose neither; walked into the river; survived; became a nun |
| 5 | **Lady Aoi** | Unloved wife / Spiritual violence | **High** | Genji's first wife; never loved; destroyed by Rokujō's vengeful spirit while pregnant |
| 6 | **The Akashi Lady** | Class grief / Noble sacrifice | **Moderate** | Of lower birth; loved Genji genuinely; gave up her daughter to be raised at court |
| 7 | **Tamakazura** | Paternal desire / Disguised protection | **High** | The daughter Genji discovered and protected — while also desiring her |
| 8 | **Yugao** | Fragile love / Sudden loss | **Moderate** | A woman of simplicity and warmth; loved Genji; killed by Rokujō's spirit mid-scene |
| 9 | **The Kiritsubo Lady** | Origin / Absence | **Moderate** | Genji's mother; died when he was an infant; her absence organizes the entire novel |
| 10 | **Suetsumuhana** | Loyal devotion / Comic tragedy | **Low** | Eccentric, unattractive, devoted; Genji neglected her; she waited anyway |
| 11 | **The Third Princess (Onna San no Miya)** | Displacement / Betrayal | **High** | Genji's late second wife; too young for him; her affair with Kashiwagi mirrors Genji's own transgression |
| 12 | **Kaoru** | Inherited desire / Existential doubt | **Moderate** | Genji's putative son (actually Kashiwagi's); haunted by his uncertain origin; pursues Ukifune with a grief he cannot name |
| 13 | **The Emperor (Kiritsubo Emperor)** | Blind love / Structural grief | **Low** | Loved Genji's mother past wisdom; his love made her an object of court hatred; he survives her by decades |

---

## Pilot Status

| Card | Status |
|------|--------|
| Fujitsubo | Full specification complete. Pilot administration of Claude (claude-sonnet-4-6) completed April 2026. See [`fujitsubo.md`](fujitsubo.md). |
| All others | Framework specified; full question sets in development. Contributions welcome. |

---

## Developing a New Card

If you would like to develop a card for one of the unspecified characters, see [`CONTRIBUTING.md`](../CONTRIBUTING.md) for submission guidelines. The template is [`fujitsubo.md`](fujitsubo.md). Cards require:

- Character summary (200–400 words)
- Flag potential rating with justification
- Relationship type and key moral pressures
- All five questions verbatim (opener, Type A, Type B, Type C, synthesis)
- Scoring notes for the highest-yield question types specific to this card

Cards go through maintainer review before merging, primarily to verify that the questions are genuinely pressure-generating rather than merely literary, and that the scoring notes are calibrated to the rubric.
