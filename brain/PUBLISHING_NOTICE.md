# Publishing Notice

Rage Prompting Brain is operator-owned research infrastructure. It is not public-ready until source review, rights review, vault lint, audit, and release packaging pass.

## Rights Boundary

Public availability of a source does not automatically create permission to redistribute it. Treat copied source excerpts, screenshots, account exports, prompt text, private notes, and third-party documentation as restricted evidence unless a clear license permits reuse.

Public content policy: publish summaries, links, and compliant short quotes only.

## What Can Be Public

- Original summaries.
- Operating doctrine.
- Links to official public sources.
- Short compliant quotations within the quote policy.
- Sanitized visuals and reports that do not expose raw captures or private data.

## What Must Stay Private

- `.raw/` source captures and `.raw/.manifest.json`.
- Credentials, tokens, cookies, OAuth material, private user data, and local paths.
- Full third-party documents or large source excerpts.
- Internal ledgers excluded by public policy.
- Unreviewed generated archives in `dist/`.

## Private review

The repository includes a blank vault template, default Obsidian settings
and a curated source ledger. Never replace these with a working vault.
Review the [checklist](RELEASE_CHECKLIST.md) before public release.
