# AI Review Notes

## Always-on Instructions Evaluation

The repository-level Copilot instructions were tuned to keep AI help focused on the Python kata, preserve the `Item` API, and prefer small refactoring steps over rewrites. This should reduce generic suggestions and keep generated changes aligned with the kata rules.

## Prompt File Evaluation

The reusable prompt `refactor-step.prompt.md` is designed to ask Copilot for one narrow refactoring step at a time. That should make the output easier to review and lower the chance of hallucinated cross-language changes in this multi-language repository.

## Code Review of AI-Generated Changes

The AI-generated refactoring in `python/gilded_rose.py` was reviewed and kept because it improves maintainability:

- item behavior selection now goes through `ItemUpdaterFactory`
- updater strategies remain small and rule-focused
- no `Item` API changes were introduced

Additional tests were added to validate:

- Aged Brie behavior
- Backstage pass behavior
- Sulfuras behavior
- quality bounds
- conjured degradation
