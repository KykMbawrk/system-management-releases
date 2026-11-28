# Security policy

## Supported versions

Only the latest release gets fixes. The app updates itself in one click
(**Settings → App Update → Check for Updates**), so please update before reporting.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.
Report it privately: **Security → Report a vulnerability** on this repository.

Please include:

- the app version and edition (installer or portable);
- your Windows version;
- what an attacker can do and the steps to reproduce it.

You will get an answer within a few days. Please allow reasonable time for a fixed
release before you share details publicly.

## In scope

- **Updates:** the signed update manifest (ECDSA P-256), checksum verification of downloads,
  the update gateway, and how the app installs and restarts.
- **Privileges:** the app runs as administrator. Anything that lets a non-administrator, a web
  page or another program make it act without the user's confirmation.
- **Safety guards:** pump protection and fan control limits, protected system folders, data
  transfer and cleanup safeguards.

## Out of scope

- The "Unknown publisher" SmartScreen warning: the builds are not code-signed yet.
- Problems that need administrator rights you already have, or physical access to the PC.
- Vulnerabilities in third-party components that are fixed upstream - but do tell us if a
  release ships an outdated one (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).