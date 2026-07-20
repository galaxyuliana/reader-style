# Contributing to reader-style

Thanks for wanting to help! This project is deliberately small and the best
contributions keep it that way.

## Ground rules

1. **Zero dependencies.** Python 3.8+ stdlib only; no external packages.
   The validator and reader profiles must both work from a plain terminal and
   in Claude Code as a plugin.
2. **Style-only, always.** Every reader profile affects only presentation
   (sentence length, vocabulary, structure, chunking, emphasis) — never
   facts, findings, or completeness. If you change behavior, you've crossed
   the line.
3. **Honest about the evidence.** Each profile is built on published research
   for its stated reader need — ADHD, dyslexia, low literacy, ESL, or low working
   memory. `references/evidence.md` documents what the research does and does not
   support, with full citations. Keep it updated when you revise reader profiles.
4. **Everything lives in markdown.** All functionality is pure markdown in
   `skills/reader-style/SKILL.md` and `references/`; there is no runtime code.
   The validator (`validate.py`) only checks structural integrity.
5. **Precedence is strict — two separate orderings.** Signal precedence:
   explicit current request → stored prefs → profiles → universal core.
   File precedence: a project-level `.reader-style.json` replaces the
   global `~/.reader-style.json` entirely (no merging). If you change
   either, update tests and docs.

## Dev loop

```bash
python3 -m pytest tests/ -v                    # unit tests
python3 validate.py                            # structural validator
```

The pytest suite in `tests/test_validate.py` asserts each validator check
passes on the shipped repo. If you add a validator check, add a pytest
test covering it.

## Pull requests

- Profile guidance wording or evidence changes: update `references/evidence.md` if the
  change touches research claims or citations. Add a test in `tests/` for the new logic.
- Evidence citations or conflict resolutions: include the source and rationale in the PR.
- Validator (`validate.py`) changes: add a pytest test that exercises the
  new check.
- Add an entry to `CHANGELOG.md`.
- One idea per PR.

## Reporting bugs

Open an issue with your OS + Python version, the command you ran, and what you
expected vs. saw. For a config-handling bug, a minimal reproduction (e.g. the
`.reader-style.json` content that triggers it, with anything personal removed)
is the fastest path to a fix. **Never paste real `.reader-style.json` content
from a private setup** — sanitize first.
