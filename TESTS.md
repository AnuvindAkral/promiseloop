# Release 4.0 — verification

Local verification: 25 Node tests passed (17 original engine + 8 workflow tests) and 78 Chromium browser assertions passed. These are test/assertion counts, not code coverage or guarantees of production security.

## Regression scope

- Original claim checking, duplicate decisions, version preservation, imported data schema, missing and incompatible tags, RTO separation, invalid/duplicate records and export.
- Case-linked order/ticket/return trace, source abstention, editable complaint, ambiguous keyword abstention, human reason review and invalidation on edits.
- Measurement unavailable before saving a decision; selected case and latest decision linked to the plan, confirmed category carried forward, case-specific marketplace/website metric selection.
- Cohort contribution calculation and rounding, adverse growth trade-off, target-feasibility assumptions and invalid count boundaries.
- Previous retained-ROAS illustrative comparison preserved as optional explanation.
- Keyboard focus, skip link, labelled fields, unique element IDs, targeted contrast checks, 320/375/768/1280px no-overflow checks.
- Safe rendering of imported HTML-like strings, test CSP blocks injected inline scripts, no runtime errors or external requests in tested flows.

The Chromium harness uses exact HTML/scripts in a hash-authorized local document because direct local navigation is restricted in the test environment; the deployed page uses self-hosted versioned scripts. An additional intercepted HTTPS navigation attempt was blocked by browser administrator policy before loading. Hosted release and end-to-end execution must be checked after push. This is not comprehensive WCAG certification, a penetration test or actual client validation.

Commands: `node --test tests/*.test.cjs` and `python3 tests/browser_test.py` (Python Playwright + Chromium).
