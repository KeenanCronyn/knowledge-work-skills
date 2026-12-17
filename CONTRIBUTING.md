# Contributing

Keep changes small, useful and attributable. Use `skills/<name>/SKILL.md` as the core workflow and place substantial supporting detail in `references/`. Keep `catalogue.json` and the README catalogue aligned. Each skill must work alone; optional composition should be useful rather than required.

1. State the problem or repeatable failure the change addresses, and why it belongs in a skill rather than the user's task prompt.
2. Preserve the source/author and licence records. Link to an immutable source revision when known; distinguish adaptation from close port or original synthesis. Record what you changed, including examples and any platform-specific metadata.
3. Provide a positive prompt, expected observable behaviour and a negative control. Do not claim that a test ran if it is only a specification.
4. Avoid private data, secrets, company-specific instructions, proprietary content and unapproved network or write behaviour. No third-party code or assets without review. Use hypothetical examples and explain evidence limitations.
5. Run `python -m pip install -r requirements-dev.txt` then `python scripts/build.py`; inspect the generated ZIPs and test the affected skill in the target host if available. Update the changelog. Report any missing live test or source.

Keep all upstream notices. Submit original contributions under the project MIT licence. See [licensing](LICENSING.md).
