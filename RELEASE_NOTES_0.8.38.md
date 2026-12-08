# v0.8.38 — Intelligent Load Ordering

- Stable ordering from statically declared require, load_after and load_before rules.
- Preserve the previous file when conflicting rules prevent a valid ordering.
- Atomic load-order replacement and health-check reporting.
- Functional regression coverage for dependency ordering, conflicting rules and disabled optional targets.

Static declarations are not a complete runtime compatibility analysis. Interactive Windows/Darktide acceptance remains pending.
