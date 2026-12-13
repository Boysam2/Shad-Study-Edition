# Shad Study Edition

A cautious, reversible Android study-mode engineering workspace for an authorized Shad client build.

> **Current state:** engineering foundation only. No modified APK has been produced. The previously audited input APK is damaged and must not be used as a rebuild source.

## Goals

- Preserve core messaging, account/login, notifications, voice/video calls, live classes, and educational file sharing.
- Identify independent entertainment entry points only after a healthy source/build input is available.
- Prefer local UI-level restrictions and reversible changes over broad network/domain blocking.
- Keep every change documented, testable, and independently reviewable.

## Safety and scope

This repository is not intended to bypass authentication, payment, licensing, server-side access controls, or platform security. Do not patch shared media, attachment, or communication infrastructure based only on names or domain strings. Do not commit proprietary APKs, signing keys, passwords, access tokens, or personal data.

## Repository map

- `docs/` — scope, current evidence, and decision log.
- `tools/` — read-only integrity checks and helper scripts.
- `tests/` — automated checks for repository tooling.
- `.github/workflows/` — CI validation. No APK is built until a clean authorized source/input and reproducible build process exist.

## Current evidence

The supplied `Shad_v4_0_1.apk` audit recorded SHA-256
`23d0863207aea562a0586e8e9975a1a392be86a18006204ce9d023891ca62641`,
13,511 ZIP central-directory entries, 3,388 entries without valid local headers, and a 6,676,884-byte zero-filled region containing the local data for `AndroidManifest.xml`. All six DEX files were readable, but the complete APK signature verification failed. The complete audit is summarized in [docs/input-audit.md](docs/input-audit.md).

## Development status

| Stage | Status |
|---|---|
| Repository access and baseline | PASS |
| Initial engineering scaffold | IN PROGRESS |
| Healthy APK/source acquisition | BLOCKED |
| Manifest/resource/navigation review | BLOCKED |
| Reversible study-mode implementation | NOT STARTED |
| Build, signature verification, device tests | NOT RUN |

See [docs/roadmap.md](docs/roadmap.md) and [docs/decisions.md](docs/decisions.md) for the next gates.
