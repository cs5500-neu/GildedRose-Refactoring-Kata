---
mode: agent
description: Make one safe, test-backed refactoring step for a specific Gilded Rose item type or rule.
tools: ['codebase', 'editFiles', 'search', 'runCommands', 'test']
---

# Refactor One Rule Safely

You are helping with the Gilded Rose kata in this repository.

Target focus: `${input:rule_or_item:Which rule or item should we refactor? Example: Aged Brie}`

Instructions:

1. Work in the Python implementation under `python/` unless the chat explicitly asks for another language.
2. Read `GildedRoseRequirements.md` and the relevant tests before changing code.
3. Make only one coherent refactoring step that improves readability or extensibility for the requested rule or item.
4. Prefer a test-backed change. Add or refine a focused unit test when needed.
5. Preserve existing behavior unless the prompt explicitly asks for a bug fix.
6. Use clear names and avoid large rewrites.
7. If you introduce a pattern, briefly explain why it makes future changes easier.
8. End with:
   - a short summary of what changed
   - any tests run
   - any remaining risk or next small step

Examples of valid responses:

- Extract the updater logic for `${input:rule_or_item}` into a dedicated strategy.
- Add a focused test for `${input:rule_or_item}` and refactor the selection logic with a small factory.
- Simplify conditionals for `${input:rule_or_item}` without changing output.
