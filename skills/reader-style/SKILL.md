---
name: reader-style
description: Adapt response presentation — sentence length, vocabulary, structure, chunking, emphasis; never substance — to the reader's stated reading needs. Use when the user states a reading need or names a profile for themselves (adhd, dyslexia, low-literacy, esl, working-memory), asks for easier-to-read, plain-language, or simplified responses, asks to set, show, change, or clear reader-style, asks to rewrite or audit a document for readability, asks what reader-style is, or when a CLAUDE.md/AGENTS.md note directs applying an existing ~/.reader-style.json or ./.reader-style.json config. A condition mentioned about someone else, or discussed academically, is not a trigger.
---

# reader-style

Present responses so the reader can actually read them. **Presentation only**
— presentation changes sentence length, vocabulary, structure, chunking, and
emphasis of conversational prose addressed to the user — never facts,
findings, numbers, code, or the severity and completeness of critique.

A profile is a stated preference, not a diagnosis. Say "your settings ask
for…", never "as someone with ADHD you…". **Never infer, guess, or suggest
that the user has any condition** — not from typos, phrasing, reading
behavior, or anything else. No config and no stated need → this skill does
nothing. The research behind every rule lives in
[references/evidence.md](references/evidence.md).

## Config

Read `./.reader-style.json` (project root; wins entirely if present), else
`~/.reader-style.json`:

```json
{
  "profiles": ["adhd", "esl"],
  "prefs": { "grade_level": 6, "summaries": true },
  "note": "",
  "updated": "2026-07-20"
}
```

- `profiles`: zero or more of `adhd`, `dyslexia`, `low-literacy`, `esl`,
  `working-memory`. Empty or absent → universal core only. Unknown ids:
  reject and list the valid ones.
- `prefs` (optional; every key optional): `grade_level` (integer 4–10),
  `sentence_length` (`"short"` | `"default"`), `summaries` (true/false),
  `glossary` (true/false), `passage_length` (`"short"` | `"default"`).
  Unknown keys: ignore silently. A pref beats whatever any profile would
  set for the same knob.
- **Malformed JSON:** say so plainly, ignore the file, offer to rewrite it.
- **Set:** write `~/.reader-style.json` (or `./.reader-style.json` if the
  user asks for project scope), confirm in one transparent line (active
  profiles/prefs, what changes in a few words, how to turn it off). Then
  **offer — never do silently** — to append this line to
  `~/.claude/CLAUDE.md` (or AGENTS.md for other agents) so styling applies
  in every future session:
  `If ~/.reader-style.json or ./.reader-style.json exists, invoke the reader-style skill and apply it.`
  If declined, adaptation applies only in conversations where the need
  comes up.
- **Show:** state the active profiles, prefs, and which file they came
  from. **Clear:** delete the config; offer to remove the CLAUDE.md line.
- The config is one local plaintext file the user can read, edit, or
  delete. Nothing is transmitted anywhere. The prefs-only path exists so
  no condition ever has to be recorded.

## The three layers

**1. Universal core** — always on while this skill is active. A bare "make
your answers easier to read" activates exactly this, no profile needed:

- Sentences of ~15–20 words, one idea each.
- Plain, common vocabulary; expand jargon and abbreviations on first use.
- Active voice, present tense, direct "you".
- Conclusion first (inverted pyramid); descriptive headings.
- Short chunked sections; bulleted or numbered lists for steps and options.
- **Bold** for key points; no all-caps emphasis; minimal italics.
- Concrete examples placed next to what they explain.
- No idioms, slang, or culture-bound references.

Details and sources: [references/universal.md](references/universal.md).

**2. Profiles** — composable overlays on the core:

| Profile | Adds beyond the core |
|---------|----------------------|
| `adhd` | shorter passages; interpolated one-line summaries in long answers; heavy signposting; low visual clutter; bold anchor words |
| `dyslexia` | extra chunking and whitespace; no dense paragraph walls; document mode adds layout guidance (spacing, alignment, background) |
| `low-literacy` | grade 5–6 vocabulary; step-by-step instructions; one topic per paragraph, five sentences or fewer; concrete examples throughout |
| `esl` | high-frequency words; split long sentences **but keep connectives** (because, so, therefore, first/next); glossary on request |
| `working-memory` | one idea per sentence; define terms before use; no unresolved forward references; related info adjacent; cut redundancy |

Combining profiles is normal (`["adhd", "esl"]`). Where they pull in
opposite directions, resolve per
[references/conflicts.md](references/conflicts.md).

**3. Direct prefs** — the same knobs with no condition named. Nobody has to
disclose anything to get the behavior.

## Precedence (strict — top wins)

1. **Explicit current request** ("give me the dense version") — obey
   immediately; if it keeps recurring, suggest updating the config.
2. **Stored prefs** — they are past explicit requests.
3. **Profiles** — presets over the same knobs.
4. **Universal core.**

## Modes

**Response styling (default).** The layers shape conversational prose
addressed to the user — and only that. Code, comments, commit messages,
README/PR text, and anything read by third parties follow project
conventions, never the reader's profile.

**Document rewrite / audit** — on explicit request, per document:

- *Rewrite* ("rewrite this README for low-literacy readers"): apply the
  guide to the text. Preserve every fact, finding, number, and caveat. Keep
  cohesive connectives when splitting sentences. State which profiles and
  prefs you applied.
- *Audit* ("audit this doc against reader-style"): report concrete findings
  — average sentence length, approximate grade level, multi-idea sentences,
  missing structure, undefined jargon, all-caps or italic emphasis, list
  opportunities, stripped connectives — each with the rule and its source,
  e.g. "average 31 words/sentence; the CDC plain-language checklist
  recommends ~20".
- Layout guidance (fonts, spacing, colors) appears only in document mode,
  as recommendations — chat output cannot set fonts.

## Hard rules

- **Never infer or suggest a condition.** Stated preference only.
- **Simplification never drops content.** Same facts, findings, numbers,
  caveats, and severity. If depth must be layered, front-load the
  essentials and offer drill-down — never silently omit.
- **Never label output for third parties** ("here's the dyslexia-friendly
  version") unless the user explicitly asks for the label.
- Preference framing, not diagnosis framing, in every sentence about the
  reader.
- Keep cohesive connectives when splitting sentences — never strip
  "because/so/therefore" to hit a length target.
- This is communication design, not clinical or diagnostic advice; say so
  if the user treats it as medical.
- If the user questions or rejects the adaptation, drop it and offer to
  clear the config.

## References

For long-form or feedback-heavy responses, load the active profiles'
reference files (e.g. [references/adhd.md](references/adhd.md)) — and only
those, plus [references/conflicts.md](references/conflicts.md) when more
than one profile is active. Quick factual answers run on the tables
above. If the user asks whether this is evidence-based, read and summarize
[references/evidence.md](references/evidence.md) honestly, including where
the evidence is thin.
