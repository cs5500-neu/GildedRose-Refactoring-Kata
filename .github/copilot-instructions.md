# Copilot Instructions for Gilded Rose

This repository contains many language versions of the Gilded Rose kata. Unless the prompt says otherwise, work in the Python implementation under `python/`.

When assisting in this repo:

- Preserve the public `Item` shape. Do not rename its fields or change how callers construct it.
- Prefer small, test-backed refactorings over rewrites.
- Keep behavior aligned with `GildedRoseRequirements.md`.
- Use the existing Python test layout in `python/tests/test_gilded_rose.py`.
- Favor readable object-oriented refactors such as Strategy or Factory when item rules start branching.
- When adding a new rule, add or update tests first, then change production code.
- Keep `Sulfuras` at quality `80` and unchanged.
- Never let normal item quality go below `0` or above `50`.
- For `Conjured` items, preserve the existing convention that names start with `"Conjured"`.

For code review or refactoring help:

- Call out business-rule regressions before style issues.
- Explain risky changes briefly and suggest the smallest safe next step.
- If a prompt is ambiguous, assume we want minimal, maintainable changes that keep tests passing.
