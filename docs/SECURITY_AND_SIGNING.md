# Ready OS security and signing model

## Important distinction

A Git repository itself is not a single signed object. Ready OS can sign Git commits and annotated tags, and it can sign package repositories and release artifacts. These are separate trust mechanisms and must not be conflated.

## Git commits and tags

- Use verified GPG or SSH commit signatures for maintainer-authored commits when the maintainer's signing key is available.
- Sign release tags and verify them before publishing release notes.
- Never mark an unsigned commit as verified or claim that all repositories are signed merely because GitHub Actions passed.
- A signing private key must remain with its owner or in an approved protected signing service. Never commit private keys, passwords or recovery codes.

## Arch package repository

- Packages are built reproducibly where practical and signed with a dedicated Ready OS package-signing key.
- The public key fingerprint is published through an independently verifiable channel and included in installation documentation.
- The repository database and package archives must be signed. Clients must use pacman's signature verification; never configure `SigLevel = Never`.
- Rotate and revoke keys through a documented process. A compromised key requires a new trust root and clear user instructions.
- Ready OS packages must not impersonate Arch packages or overwrite Arch-owned packages without an explicit conflict and migration plan.

## Release artifacts

- ISO images need a SHA-256 checksum and a detached signature.
- Release metadata must identify the exact version, architecture, build commit, checksum, signature and mirror URLs.
- A GitHub release or mirror URL is not proof of authenticity by itself.
- Keyless artifact signing with GitHub Actions OIDC/Sigstore may be used for CI-produced artifacts, provided the workflow identity and provenance are verified by clients.

## Current limitations

The current development environment does not have the owner's private GPG/SSH signing key or the Ready OS package-signing private key. GitHub connector access does not expose repository secrets. Therefore this repository cannot truthfully sign all existing commits, tags, packages or release artifacts from this session. No private key should be generated or stored in the public repository as a shortcut.

The signing workflow, public-key distribution, revocation process and protected CI permissions must be configured before a public beta is labelled signed or verified.
