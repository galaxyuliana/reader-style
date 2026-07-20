# reader-style

Adapt your AI agent's response **presentation** — sentence length,
vocabulary, structure, chunking — to your stated reading needs. Never the
substance: same facts, same findings, same severity of critique, presented
so you can actually read them.

A [Claude Code](https://claude.com/claude-code) plugin skill. Pure
markdown, no runtime code, agent-agnostic in spirit — any agent that reads
`SKILL.md` files can use it. Built on published evidence: ISO 24495-1,
WCAG, the BDA Dyslexia Style Guide, and the studies behind them.

## What it does

Three layers, strongest first:

| Layer | What it is |
|-------|------------|
| Universal core | always-on easy-read base: short one-idea sentences, plain words, front-loaded conclusions, chunking, lists, bold key points |
| Profiles | composable evidence-based overlays: `adhd`, `dyslexia`, `low-literacy`, `esl`, `working-memory` |
| Direct prefs | the same knobs (`grade_level`, `summaries`, `glossary`, …) with no condition named — nobody has to disclose anything |

The same build-failure explanation, two ways:

> **Default:** "The build failure stems from an incompatibility between the
> lockfile's resolved dependency graph and the version constraints
> introduced in your most recent manifest revision; regenerating the
> lockfile after pinning the offending package should remediate the issue."

> **reader-style (`adhd` + `esl`):** "Your lockfile is **out of date**.
> **Regenerate it** and the build passes.
>
> What happened, step by step:
> 1. You updated `package.json`. It now asks for version 2 of a package.
> 2. Your lockfile still lists version 1, **because** lockfiles do not
>    update themselves.
> 3. The build reads both files, sees the conflict, **so** it stops.
>
> **Fix:** run `npm install`. This rewrites the lockfile. Then re-run the
> build."

Same facts in both. That's the point.

## Install

From the plugin marketplace:

```
/plugin marketplace add galaxyuliana/reader-style
/plugin install reader-style@reader-style
```

Or clone and add manually:

```
git clone https://github.com/galaxyuliana/reader-style
/plugin marketplace add ./reader-style
```

## Use

Tell your agent what you need, once:

> I have ADHD and English isn't my first language — set up reader-style.

It saves `~/.reader-style.json` (a project-level `.reader-style.json`
overrides it) and offers to add one line to your `~/.claude/CLAUDE.md` so
the styling applies in every future session. You never have to name a
condition: "set up reader-style, grade 6 vocabulary, with summaries" works
too. Also works: "show my reader-style config", "clear it", "rewrite this
README for low-literacy readers", "audit this doc against reader-style".

## How it decides (strict precedence)

1. What you ask for right now — always wins.
2. Stored prefs from your config.
3. Your profiles' defaults.
4. The universal core.

Hard rules: conversational prose only (your code, commits, and PR text
follow project conventions); simplification never drops facts, numbers,
caveats, or severity; it never labels output for third parties; and it
never, ever guesses — profiles exist only because you stated them. Saying
"drop the reader-style thing" switches everything off.

## The evidence, honestly

The core rules rest on standards (ISO 24495-1:2023, WCAG 2.1/2.2, BDA
Style Guide 2023) and controlled studies — extra letter spacing made
dyslexic children read 20% faster with half the errors (Zorzi et al.
2012), and interpolated questions halved mind-wandering (Szpunar et al.
2013). It is honest about the rest: ADHD formatting evidence is thin and
partly extrapolated, and the popular "dyslexia fonts" don't survive
testing (Kuster et al. 2018; Wery & Diliberto 2017) — so this skill
recommends well-set mainstream typography instead. The full account, with
citations: [evidence.md](skills/reader-style/references/evidence.md).

## Privacy

Your settings live in one local plaintext JSON file that you can read,
edit, or delete. Nothing is transmitted anywhere. The prefs-only path
exists so you can get every behavior without recording any condition at
all.

## FAQ

**Do I have to say I have a condition?** No. Direct prefs give you the
same knobs with nothing named. Profiles are just presets.

**Will it dumb answers down?** No. It changes presentation, never
content: same facts, same findings, same caveats, same severity. That
rule is hard-coded in the skill.

**Is this medical advice?** No. It is communication design — evidence
about what makes text readable, applied to an agent's output.

## Contributing

Profile guidance, conflict resolutions, and evidence citations all live in
plain markdown — PRs welcome. Run `python3 validate.py` before submitting;
CI runs the same checks. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 [galaxyuliana](https://github.com/galaxyuliana)

## Related

- [mbti-style](https://github.com/galaxyuliana/mbti-style) — adapt
  response style to your stated MBTI type, honest about the science.
- [wiki-graph](https://github.com/galaxyuliana/wiki-graph) —
  agent-agnostic markdown knowledge graphs.
- [skill-graph](https://github.com/galaxyuliana/skill-graph) — see what
  your agent actually knows.
