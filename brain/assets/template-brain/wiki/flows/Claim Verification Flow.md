---
type: "flow"
title: "Claim Verification Flow"
domain: "Rage prompting for creative direction and bug reproduction"
status: "seed"
created: "{{date}}"
updated: "{{date}}"
tags:
  - "domain/rage-prompting-for-creative-direction-and-bug-reproduction"
  - "type/flow"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Source Intake Workflow]]"
  - "[[Best Practices Kernel]]"
source_urls: []
---

# Claim Verification Flow

Confidence tag: practitioner.

## Trigger

A note, deliverable, report, or answer contains a claim that could affect a decision.

## Prerequisites

- Read [[CONVENTIONS]].
- Read [[Hot]], [[Index]], and the relevant folder hub.
- Confirm `.raw/` remains immutable.
- Confirm the task is advisory and read-only under advisory-read-only-v1.

## Steps

1. Gather context from wiki notes and source ledgers.
2. Name the claim, change, or decision being handled.
3. Check source coverage and confidence tags.
4. Record gaps in [[wiki/gaps/_index|Gaps Hub]] or questions in [[wiki/questions/_index|Questions Hub]].
5. Produce the smallest useful output.
6. Verify the output against source notes, raw hashes, or official URLs.
7. Update [[Log]] and [[Hot]] when the run changes vault state.

## Outputs

- A sourced note, claim-ledger row, deliverable update, or next-action record.
- Confidence tags attached to every claim.
- Clear no data wording when evidence is missing.

## Gates

- No unsupported domain claim.
- No public release without `PUBLISHING_NOTICE.md` review.
- No external mutation without explicit approval and rollback.
- No deliverable or report without a source citation.

## Failure Modes

- Source is stale or absent: say no data and open a question note.
- Claim has only one source: keep SINGLE-SOURCE visible.
- Evidence conflicts: tag contested and keep both sides visible.
- Context is polluted: update [[Hot]] and [[Log]] and restart in a clean session.

## Sources

- [[CONVENTIONS]]
- [[Source Intake Workflow]]
- [[Research Refresh Workflow]]
- [[Best Practices Kernel]]

## Rollback

Revert confidence changes and claim-ledger edits in local git if verification was wrong.

## Related

- [[Index]]
- [[Dashboard]]
- [[Source Intake Workflow]]
- [[Best Practices Kernel]]
