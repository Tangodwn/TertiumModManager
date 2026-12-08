# v0.8.37 — Mod Integrity & Repair

- Repair Selected reinstalls a tracked normal mod from its verified same-version cache.
- Rejects missing or tampered archives, ambiguous folder ownership and mismatched archive roots.
- Uses existing backup and install machinery and rebuilds the load order.
- Adds a functional regression test for disabled-state preservation and tamper rejection.

Repair requires a verified cached archive; automatic redownload and native interactive acceptance are not included.
