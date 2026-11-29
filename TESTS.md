# Release 4.1 verification

## Results

- JavaScript syntax checks passed for app.js, engine.js and workflow.js.
- 25 Node engine/workflow tests passed.
- 85 Chromium browser assertions passed.

The browser regression suite checks the full investigation-to-measurement path, recommended correction shortcut, rejection of unsupported/invalid claims, prevention of duplicate decisions, case-specific measurement, preserved reviewed reasons, unknown attribution, financial calculations, optional detail panels, import/export, keyboard focus, responsive overflow at 320/375/768/1280 px, targeted contrast, safe rendering of input, and reset. No runtime errors or external requests were observed in the harness.

The browser harness embeds the exact scripts and uses their hashes in an adapted Content Security Policy, since direct navigation is restricted in the test environment. The deployed site uses its original self-only script policy. Hosted execution and deployment are not established by the local tests. This is not a full accessibility certification, penetration test or evidence of business impact. No real client data is used.

## Reproduce

```sh
node --check app.js && node --check engine.js && node --check workflow.js
node --test tests/*.cjs
python3 tests/browser_test.py
```
