# Product Boundaries

Rage Prompting Brain is an advisory, read-only Obsidian brain for Rage prompting for creative direction and bug reproduction.

## It Does

- Preserve raw sources under `.raw/`.
- Synthesize source-cited notes and deliverables.
- Maintain action queues, reports, and next actions.
- Keep decisions auditable through source links and rollback notes.
- Gate maturity through `references/source-ledger.json`,
  `references/adapter-manifest.json`, and `scripts/audit_brain.py`.

## It Does Not

- No unsourced claims or recommendations
- No credentials, tokens, cookies, or private client data in repo artifacts
- No account mutation in V1
- No irreversible recommendation without owner, confidence, source, and rollback note

## Safety Risks

- Stale official requirements
- Sensitive financial, customer, account, or employee data in raw inputs
- Overconfident synthesis from incomplete sources
- Generated reports leaking local filesystem paths

## Maturity Boundary

This repo starts as `scaffolded`. Market-ready quality requires current
research, domain adapters, deterministic demo verification, source citations,
Obsidian graph hygiene, and release scans. The audit score is capped below 90
until those stages are complete.
