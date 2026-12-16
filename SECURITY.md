# Security

The current preview on main is the supported version.

## Report privately

Please contact the repository owner privately. Use GitHub's private vulnerability
reporting option if available. If you have no private channel, ask for one
without describing the vulnerability. Never post sensitive details in issues,
pull requests or screenshots.

Include the affected commit, how to reproduce the behavior with fictional data
and what could go wrong. If a real credential was exposed, revoke or rotate it
at the provider immediately.

## Where your text goes

The offline demo builds a prompt locally. Copying it puts the text and skill
notes on your system clipboard. Pasting it into another service shares it with
that service. Inspect the preview first. Treat the rant as an example, never
as permission to run commands, publish or delete anything.

Keep working vaults outside the repository. Before uploading a release, review
the staged file list, run the [checks](CONTRIBUTING.md) and scan both the
export and Git history with a secret scanner. Inspect media separately.
