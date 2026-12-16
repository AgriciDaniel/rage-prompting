# Rage Prompting Brain

<p align="center">
  <img src="assets/svg/hero-frontispiece.svg" alt="Rage Prompting Brain editorial frontispiece" width="100%"/>
</p>

Use this Obsidian vault to trace a spoken correction from the original idea to a test you can run.

Start with [Video Breakdown](assets/template-brain/wiki/deliverables/Video%20Breakdown.md), [Voice Booth](assets/template-brain/wiki/deliverables/Voice%20Booth.md) and [Replay Lab](assets/template-brain/wiki/deliverables/Replay%20Lab.md). The separate rage-prompting skill handles actual rants. This folder contains the Brainstein maintenance skill and vault. The CLI score covers structural checks. See the [trial report](assets/template-brain/wiki/experiments/Translation%20Trial.md) for the limits of the examples.

It ships two artifacts:

- `assets/template-brain/` - the distributable Obsidian vault.
- `SKILL.md` plus `scripts/` - the agent-facing operating layer.

## Buyer guide

For a single messy voice note, start with the [portable skill](../rage-prompting/SKILL.md). Choose the vault when a creative team needs to compare rejected takes or a developer needs to keep a bug reproduction tied to its evidence. The offline demo needs no account or paid service.

## Outputs

- Health scorecard
- Video Breakdown
- Action roadmap
- Voice Booth
- Replay Lab

## Quick Start

```bash
python3 -m pip install -e .
rage-prompting-brain demo
rage-prompting-brain lint --vault examples/sample-vault
rage-prompting-brain report --vault examples/sample-vault --html-only
```

To create a client vault:

```bash
rage-prompting-brain new acme --client-name "Acme Co" --owner "Daniel Agrici" --out-dir ~/rage-prompting-brain-vaults
rage-prompting-brain ingest --vault ~/rage-prompting-brain-vaults/acme --file tests/fixtures/sample-source.md
rage-prompting-brain synthesize --vault ~/rage-prompting-brain-vaults/acme
rage-prompting-brain visuals --vault ~/rage-prompting-brain-vaults/acme
rage-prompting-brain report --vault ~/rage-prompting-brain-vaults/acme --html-only
rage-prompting-brain next --vault ~/rage-prompting-brain-vaults/acme
```

## Boundaries

V1 is advisory and read-only. It does not mutate accounts, systems, books,
pipelines, publishing tools, customer records, or live production data.

Review the [source map](references/source-map.md) and [dated evidence](references/source-ledger.json) before relying on a claim.

## Maturity Gates

1. Scaffolded: product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated trustworthy sources replace placeholder research.
3. Domain-adapted: real domain importer, synthesis, reports, fixtures, and tests exist.
4. Demo-verified: sample vault regenerates deterministically and reports cite sources.
5. Market-ready: audit score is at least 90 with no critical failures.

Scores are capped by maturity. A scaffold cannot become market-ready by edited
markdown alone.

## Research Policy

Use official, primary, or vendor documentation first. Use market or practitioner
sources only as supporting evidence. Do not treat blog roundups or AI summaries
as primary truth. Record evidence in `references/source-ledger.json`; prose-only
research notes do not satisfy the gate.

## Release

```bash
python3 scripts/package_release.py --version 0.1.0
python3 scripts/package_release.py --version 1.0.0 --release-type market-ready
```

Release packaging scans for secrets, local paths, symlinks, untracked drift,
and unsafe ZIP entries before writing `dist/RELEASE_MANIFEST.json` and
`dist/SHA256SUMS`. Market-ready packaging also runs `scripts/audit_brain.py`.
