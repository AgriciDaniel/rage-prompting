# Safety Gates

V1 is read-only and advisory unless a future release explicitly adds approved,
reversible mutation.

## Refusal Rules

- No unsourced claims or recommendations
- No credentials, tokens, cookies, or private client data in repo artifacts
- No account mutation in V1
- No irreversible recommendation without owner, confidence, source, and rollback note

## Safety Risks

- Stale official requirements
- Sensitive financial, customer, account, or employee data in raw inputs
- Overconfident synthesis from incomplete sources
- Generated reports leaking local filesystem paths

## Release-Blocking Gates

- Current trustworthy sources are missing.
- Raw source provenance is missing.
- Deliverables contain unsupported claims.
- Credentials or private client data are present.
- A mutation path exists without approval and rollback.
