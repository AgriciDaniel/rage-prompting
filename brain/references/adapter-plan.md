# Rage Prompting Brain Adapter Plan

Status: required before domain-adapted maturity.

## Raw Input Types

- Redacted text rants and correction notes

## Required Implementation

- Define one schema per raw input type.
- Build at least one real domain importer or ingestion path.
- Build one domain-specific synthesis module.
- Build one report renderer with source citations.
- Add sanitized fixtures and tests for every supported input type.

## Safety Refusals

- No unsourced claims or recommendations
- No credentials, tokens, cookies, or private client data in repo artifacts
- No account mutation in V1
- No irreversible recommendation without owner, confidence, source, and rollback note

## Completion Gate

This plan is complete only when domain-specific importer, synthesis, report,
fixtures, and tests replace the generic scaffold.
