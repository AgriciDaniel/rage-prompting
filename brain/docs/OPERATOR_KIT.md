# Rage Prompting Brain Operator Kit

## Five-Minute Path

```bash
python3 -m pip install -e .
rage-prompting-brain demo
rage-prompting-brain lint --vault examples/sample-vault
rage-prompting-brain report --vault examples/sample-vault --html-only
```

Open `examples/sample-vault/` in Obsidian and read:

1. `CODEX.md`
2. `wiki/hot.md`
3. `wiki/index.md`
4. `wiki/meta/dashboard.md`

## Client Vault

```bash
rage-prompting-brain new acme --client-name "Acme Co" --owner "Daniel Agrici" --out-dir ~/rage-prompting-brain-vaults
rage-prompting-brain ingest --vault ~/rage-prompting-brain-vaults/acme --file tests/fixtures/sample-source.md
rage-prompting-brain synthesize --vault ~/rage-prompting-brain-vaults/acme
rage-prompting-brain report --vault ~/rage-prompting-brain-vaults/acme --html-only
```

## Research Rule

Refresh current official or primary sources before turning this scaffold into a
domain-specific release. If the sources are not refreshed, keep the product in
generic scaffold status.

Research evidence must be written into `references/source-ledger.json` with
source URL, source type, retrieved date, refresh due date, confidence, and claim
coverage. Markdown research notes alone do not satisfy market-ready release.

## Adapter Rule

Domain-adapted status requires `references/adapter-manifest.json` to name real
schemas, importer paths, synthesis modules, report renderers, fixtures, and
tests. Generic scaffold scripts are intentionally capped below market-ready.
